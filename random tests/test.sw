- { My first working SwitchScript workflow } -

SWITCH "Backup"

    TASK "Files"
        PRINT "Starting backup..."
        WAIT 2
        PRINT "Copying files..."
        WAIT 2
        PRINT "Backup finished!"
    END TASK

    TASK "Cleanup"
        PRINT "Cleaning temporary files..."
        WAIT 1
        PRINT "Cleanup complete!"
    END TASK

END SWITCH