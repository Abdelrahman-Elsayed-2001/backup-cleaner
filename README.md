# Backup Cleaner

Three small Python scripts that copy backups to a second location and delete the old ones. They use only the standard library.

<div dir="rtl">

ثلاث سكريبتات صغيرة لنسخ الـ backups لمكان ثاني وحذف القديم منها.

</div>

| Script | Copies | Keeps |
| --- | --- | --- |
| `copy_keep_days.pyw` | Local folder to network share | The last `KEEP_DAYS` days (10), in both places |
| `copy_keep_newest.py` | Local folder to network share | The newest `KEEP_COUNT` items (7), on the share only |
| `keep_newest.py` | Nothing | The newest `KEEP_COUNT` items (5), in both places |

The two copying scripts skip deletion when nothing was copied, so a failed backup does not remove old ones.

## Usage

1. Edit the paths and limits at the top of the script. The folder of `LOG_FILE` must exist.
2. Run it once by hand and read the log.
3. Schedule it with Task Scheduler or cron.

**These scripts delete files permanently.** Everything in the folders counts as a backup, so point them only at folders that hold nothing else.

## Author

[Abdelrahman-Elsayed-2001](https://github.com/Abdelrahman-Elsayed-2001)
