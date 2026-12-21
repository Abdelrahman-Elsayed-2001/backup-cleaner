import os
import shutil
import logging

# --- Configuration (Use absolute paths for Windows stability) ---
LOCAL_PATH = r"D:\DailyBackup"
SHARED_PATH = r"\\server\share\Backup"
LOG_FILE = r"D:\BackupLogs\backup_cleanup.log"
KEEP_COUNT = 7
copy_done = False

# --- Logging Setup ---
logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)


def copy_old_backups():
    global copy_done
    try:
        if not os.path.exists(LOCAL_PATH):
            logging.error(f"Local path {LOCAL_PATH} does not exist. Cannot copy old backups.")
            return

        if not os.path.exists(SHARED_PATH):
            os.makedirs(SHARED_PATH)
            logging.info(f"Created copy path: {SHARED_PATH}")

        for item in os.listdir(LOCAL_PATH):
            src = os.path.join(LOCAL_PATH, item)
            dst = os.path.join(SHARED_PATH, item)

            try:
                # If target directory already exists, remove it first to avoid copytree error
                if os.path.isdir(src):
                    if os.path.exists(dst):
                        shutil.rmtree(dst)
                    shutil.copytree(src, dst)
                else:
                    shutil.copy2(src, dst)
                
                logging.info(f"Successfully copied {src} to {dst}")
                copy_done = True
            except Exception as e:
                logging.error(f"Failed to copy {src} to {dst}: {str(e)}")

    except Exception as e:
        logging.critical(f"Unexpected script error during copying: {str(e)}")


def cleanup_old_backups():
    if not copy_done:
        logging.info("No backups were successfully copied. Skipping cleanup for safety.")
        return
    try:
        if not os.path.exists(SHARED_PATH):
            logging.error(f"path {SHARED_PATH} does not exist.")
            return

        items = [os.path.join(SHARED_PATH, f) for f in os.listdir(SHARED_PATH)]
        
        if not items:
            logging.info("No backups found in the directory.")
            return

        items.sort(key=os.path.getmtime, reverse=True)
        to_delete = items[KEEP_COUNT:]

        if not to_delete:
            logging.info(f"Total backups count ({len(items)}) is within the limit. Nothing to delete.")
            return

        logging.info(f"Found {len(items)} backups. Keeping the newest {KEEP_COUNT}. Proceeding to clean up {len(to_delete)} old items.")

        for path in to_delete:
            try:
                if os.path.isdir(path):
                    shutil.rmtree(path)
                else:
                    os.remove(path)
                logging.info(f"Successfully deleted old backup: {path}")
            except Exception as e:
                logging.error(f"Failed to delete {path}: {str(e)}")

    except Exception as e:
        logging.critical(f"Unexpected script error: {str(e)}")

if __name__ == "__main__":
    copy_old_backups()
    cleanup_old_backups()