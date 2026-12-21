import os
import shutil
import logging

# --- Configuration ---
LOCAL_PATH = "/backup/local/"
SHARED_PATH = "/mnt/remote_backup/"
LOG_FILE = "/backup/backup_cleanup.log"
KEEP_COUNT = 5

# --- Logging Setup ---
logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

def cleanup_old_backups(delete_path):
    try:
        if not os.path.exists(delete_path):
            logging.error(f"Local path {delete_path} does not exist.")
            return

        # Get all items (files and directories) in the path
        items = [os.path.join(delete_path, f) for f in os.listdir(delete_path)]
        
        if not items:
            logging.info("No backups found in the directory.")
            return

        # Sort items by modification time (Newest first)
        items.sort(key=os.path.getmtime, reverse=True)

        # Separate the items to delete (everything after the newest 5)
        to_delete = items[KEEP_COUNT:]

        if not to_delete:
            logging.info(f"Total backups count ({len(items)}) is within the limit. Nothing to delete.")
            return

        logging.info(f"Found {len(items)} backups. Keeping the newest {KEEP_COUNT}. Proceeding to clean up {len(to_delete)} old items.")

        # Loop and delete older items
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
    cleanup_old_backups(LOCAL_PATH)
    cleanup_old_backups(SHARED_PATH)