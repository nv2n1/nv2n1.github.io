---
title: "storeBackupUpdateBackup(1)"
name: "storebackupupdatebackup"
section: "1"
letter: "s"
url: "/docs/linux/man/1-storebackupupdatebackup/"
description: "storeBackupUpdateBackup.pl – updates / finalizes backups created by storeBackup.pl with option --lateLink, --lateCompress"
---

<p>storeBackupUpdateBackup.pl – updates / finalizes backups created by storeBackup.pl with option --lateLink, --lateCompress</p> <h2>SYNOPSIS</h2>
<pre><code>        storeBackupUpdateBackup.pl -b backupDirectory [--autorepair]
              [--print] [--verbose] [--debug] [--lockFile] [--noCompress]
              [--progressReport number] [--checkOnly] [--copyBackupOnly]
              [--dontCopyBackup] [-A archiveDurationDeltaCache]
              [--dontDelInDeltaCache] [--createNewSeries]
              [--noWarningDiffSeriesInBackupCopy] [--maxHardLinks]
              [--logFile
               [--plusLogStdout] [--suppressTime] [-m maxFilelen]
               [[-n noOfOldFiles] | [--saveLogs]]
               [--compressWith compressprog]]
        storeBackupUpdateBackup.pl --interactive --backupDir topLevlDir
              [--autorepair] [--print]
        storeBackupUpdateBackup.pl --genBackupBaseTreeConf directory
        storeBackupUpdateBackup.pl --genDeltaCacheConf directory</code></pre><h2>WARNING</h2>
<pre>  !!! USAGE IN PARALLEL WITH storeBackup.pl CAN DESTROY YOUR BACKUPS !!!
</pre> <h2>OPTIONS</h2>
<dl> 
<dt><b>--interactive</b>, <b>-i</b></dt> 
<dd> <pre>    interactive mode for reparing / deleting currupted
    backups created with option '--lateLinks'
    </pre> </dd> 
<dt><b>--backupDir</b>, <b>-b</b></dt> 
<dd> <pre>    top level directory of all backups (must exist)
    </pre> </dd> 
<dt><b>--autorepair</b>, <b>-a</b></dt> 
<dd> <pre>    repair simple inconsistencies automatically without
    requesting the action
    </pre> </dd> 
<dt><b>--print</b></dt> 
<dd> <pre>    print configuration read from configuration file and stop
    </pre> </dd> 
<dt><b>--verbose</b>, <b>-v</b></dt> 
<dd> <pre>    verbose messages
    </pre> </dd> 
<dt><b>--debug</b>, <b>-d</b></dt> 
<dd> <pre>    generate detailed information about the files
    with the linking information in it
    </pre> </dd> 
<dt><b>--lockFile</b>, <b>-L</b></dt> 
<dd> <pre>    lock file, if exist, new instances will finish if
    an old is already running
    If set to the same file as in storeBackup it will
    prevent $prog from running in parallel
    to storeBackup, default is $lockFile
    this type of lock files does not work across multiple servers
    and is not designed to separate storeBackup.pl and
    storeBackupUpdateBackup.pl or any other storeBackup
    process in a separate PID space
    Default lock file for root is in /var/lock, for others in \$HOME
    </pre> </dd> 
<dt><b>--noCompress</b></dt> 
<dd> <pre>    maximal number of parallel compress operations,
    default = chosen automatically
    </pre> </dd> 
<dt><b>--checkOnly</b> <b>-c</b></dt> 
<dd> <pre>    do not perform any action, only check consistency
    </pre> </dd> 
<dt><b>--copyBackupOnly</b></dt> 
<dd> <pre>    only do task to replicate incremental (lateLinks)
    backup; no hard linking, compression, etc.
    </pre> </dd> 
<dt><b>--dontCopyBackup</b></dt> 
<dd> <pre>    do not do any replication task to copy
    incremental (lateLink) backups
    NOTE: if used on the master cache, this option disrupts the data
    flow for replication!
    </pre> </dd> 
<dt><b>--archiveDurationDeltaCache</b> <b>-A</b></dt> 
<dd> <pre>    Duration after which already in backupCopy copied and linked
    backups will be deleted. This affects all series in
    deltacaches processedBackups directory.
    The duration has to be specified in format 'dhms', eg.
    10d4h means 10 days and 4 hours, default is 99d
    (similar to option keepAll in storeBackupDel.pl)
    </pre> </dd> 
<dt><b>--dontDelInDeltaCache</b> do not delete any backup in deltaCache</dt> 
 
<dt><b>--createNewSeries</b> <b>-C</b></dt> 
<dd> <pre>    Automatically create new series in deltaCache and the
    replication directory / directories. This is especially useful
    if you use wildcards to specify series name which should be
    added 'on the fly'
    </pre> </dd> 
<dt><b>--progressReport</b></dt> 
<dd> <pre>    print progress report:
    </pre> </dd>
</dl> <dl> 
<dt>after each 'number' files when compressing</dt> 
 
<dt>after each 'number * 1000' files when linking</dt> 
 
<dt>after each 'number * 10000' files when performing chmod</dt> 

</dl> 
<dl> 
<dt><b>--noWarningDiffSeriesInBackupCopy</b>, <b>-N</b></dt> 
<dd> <pre>    do not write a warning if there is a different set of series
    inside the backup copy (replication directory) than in the
    actual deltaCache
    </pre> </dd> 
<dt><b>--maxHardLinks</b></dt> 
<dd> <pre>    maximum number of hard links to use
    zero (default) means limit depends on file system used only
    </pre> </dd> 
<dt><b>--logFile</b>, <b>-l</b></dt> 
<dd> <pre>    logFile, Default: stdout
    </pre> </dd> 
<dt><b>--plusLogStdout</b></dt> 
<dd> <pre>    if you specify a log file with --logFile you can
    additionally print the output to STDOUT with this flag
    </pre> </dd> 
<dt><b>--suppressTime</b></dt> 
<dd> <pre>    suppress output of time in logfile
    </pre> </dd> 
<dt><b>--maxFilelen</b>, <b>-m</b></dt> 
<dd> <pre>    maximal length of log file, default = 1e6
    </pre> </dd> 
<dt><b>--noOfOldFiles</b>, <b>-n</b></dt> 
<dd> <pre>    number of old log files, default = 5
    </pre> </dd> 
<dt><b>--saveLogs</b></dt> 
<dd> <pre>    save log files with date and time instead of deleting the
    old (with [-noOfOldFiles])
    </pre> </dd> 
<dt><b>--compressWith</b></dt> 
<dd> <pre>    compress saved log files (e.g. with 'gzip -9').
    default is 'bzip2'
    </pre> </dd> 
<dt><b>--genBackupBaseTreeConf</b></dt> 
<dd> <pre>    generate a template of the backup-copy configuration file
    for the backup directories (both source and target)
    </pre> </dd> 
<dt><b>--genDeltaCacheConf</b></dt> 
<dd> <pre>    generate a template of the backup-copy configuration file
    for the deltaCache directory
    </pre> </dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2008-2022 by Heinz-Josef Claes. Published under the GNU General Public License v3 or any later version</p>
