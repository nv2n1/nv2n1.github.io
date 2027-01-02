---
title: "storeBackupDel(1)"
name: "storebackupdel"
section: "1"
letter: "s"
url: "/docs/linux/man/1-storebackupdel/"
description: "storeBackupDel.pl – this program deletes backups created by storeBackup"
---

<p>storeBackupDel.pl – this program deletes backups created by storeBackup</p> <h2>SYNOPSIS</h2>
<pre><code>        storeBackupDel.pl [-f configFile] [--print]
        [-b backupDirectory] [-S series] [--doNotDelete]
        [--deleteNotFinishedDirs] [-L lockFile]
        [--keepAll timePeriod] [--keepWeekday entry] [--keepFirstOfYear]
        [--keepLastOfYear] [--keepFirstOfMonth] [--keepLastOfMonth]
        [--keepFirstOfWeek] [--keepLastOfWeek]
        [--keepDuplicate] [--keepMinNumber] [--keepMaxNumber]
        [-l logFile
         [--plusLogStdout] [--suppressTime] [-m maxFilelen]
         [[-n noOfOldFiles] | [--saveLogs]
         [--compressWith compressprog]]</code></pre><h2>WARNING</h2>
<pre>  !!! USAGE IN PARALLEL WITH storeBackup.pl CAN DESTROY YOUR BACKUPS !!!
</pre> <h2>OPTIONS</h2>
<dl> 
<dt><b>--file</b>, <b>-f</b></dt> 
<dd> <pre>    configuration file (instead of parameters)
    </pre> </dd> 
<dt><b>--print</b></dt> 
<dd> <pre>    print configuration read from configuration file and stop
    </pre> </dd> 
<dt><b>--backupDir</b>, <b>-b</b></dt> 
<dd> <pre>    top level directory of all backups (must exist)
    </pre> </dd> 
<dt><b>--series</b>, <b>-S</b></dt> 
<dd> <pre>    directory of backup series
    same parameter as in storeBackup / relative path
    from backupDir, default is 'default'
    </pre> </dd> 
<dt><b>--lockFile</b>, <b>-L</b></dt> 
<dd> <pre>    lock file, if exists, new instances will finish if
    an old is already running, default is $lockFile
    this type of lock files does not work across multiple servers
    and is not designed to separate storeBackup.pl and
    storeBackupUpdateBackup.pl or any other storeBackup
    process in a separate PID space
    Default lock file for root is in /var/lock, for others in \$HOME
    </pre> </dd> 
<dt><b>--doNotDelete</b></dt> 
<dd> <pre>    test only, do not delete any backup
    </pre> </dd> 
<dt><b>--deleteNotFinishedDirs</b></dt> 
<dd> <pre>    delete old backups which where not finished
    this will not happen if doNotDelete is set
    </pre> </dd> 
<dt><b>--keepAll</b></dt> 
<dd> <pre>    keep backups which are not older than the specified amount
    of time. This is like a default value for all days in
    --keepWeekday. Begins deleting at the end of the script
    the time range has to be specified in format 'dhms', e.g.
    10d4h means 10 days and 4 hours
    default = $keepAll;
    </pre> </dd> 
<dt><b>--keepWeekday</b></dt> 
<dd> <pre>                    keep backups for the specified days for the specified
                    amount of time. Overwrites the default values chosen in
                    --keepAll. 'Mon,Wed:40d Sat:60d10m' means:
                        keep backups of Mon and Wed 40days + 5mins
                        keep backups of Sat 60days + 10mins
                        keep backups of the rest of the days like spcified in
                                --keepAll (default $keepAll)
                    if you also use the 'archive flag' it means to not
                    delete the affected directories via --keepMaxNumber:
                       a10d4h means 10 days and 4 hours and 'archive flag'
                    e.g. 'Mon,Wed:a40d Sat:60d10m' means:
                        keep backups of Mon and Wed 40days + 5mins + 'archive'
                        keep backups of Sat 60days + 10mins
                        keep backups of the rest of the days like specified in
                                --keepAll (default $keepAll)
    </pre> </dd> 
<dt><b>--keepFirstOfYear</b></dt> 
<dd> <pre>    do not delete the first backup of a year
    format is timePeriod with possible 'archive flag'
    </pre> </dd> 
<dt><b>--keepLastOfYear</b></dt> 
<dd> <pre>    do not delete the last backup of a year
    format is timePeriod with possible 'archive flag'
    </pre> </dd> 
<dt><b>--keepFirstOfMonth</b></dt> 
<dd> <pre>    do not delete the first backup of a month
    format is timePeriod with possible 'archive flag'
    </pre> </dd> 
<dt><b>--keepLastOfMonth</b></dt> 
<dd> <pre>    do not delete the last backup of a month
    format is timePeriod with possible 'archive flag'
    </pre> </dd> 
<dt><b>--firstDayOfWeek</b></dt> 
<dd> <pre>    default: 'Sun'. This value is used for calculating
    --keepFirstOfWeek and --keepLastOfWeek
    </pre> </dd> 
<dt><b>--keepFirstOfWeek</b></dt> 
<dd> <pre>    do not delete the first backup of a week
    format is timePeriod with possible 'archive flag'
    </pre> </dd> 
<dt><b>--keepLastOfWeek</b></dt> 
<dd> <pre>    do not delete the last backup of a week
    format is timePeriod with possible 'archive flag'
    </pre> </dd> 
<dt><b>--keepDuplicate</b></dt> 
<dd> <pre>    keep multiple backups of one day up to timePeriod
    format is timePeriod, 'archive flag' is not possible
    default = $keepDuplicate;
    </pre> </dd> 
<dt><b>--keepMinNumber</b></dt> 
<dd> <pre>    Keep that miminum of backups. Multiple backups of one
    day are counted as one backup. Default is 10.
    </pre> </dd> 
<dt><b>--keepMaxNumber</b></dt> 
<dd> <pre>    Try to keep only that maximum of backups. If you have
    more backups, the following sequence of deleting will
    happen:
            - delete all duplicates of a day, beginning with the
              old once, except the oldest of every day
            - if this is not enough, delete the rest of the backups
              beginning with the oldest, but *never* a backup with
              the 'archive flag' or the last backup
    </pre> </dd> 
<dt><b>--keepRelative</b>, <b>-R</b></dt> 
<dd> <pre>    Alternative deletion scheme. If you use this option, all other
    keep options are ignored. Preserves backups depending
    on their *relative* age. Example:
    -R '1d 7d 61d 92d'
        will (try to) ensure that there is always
        - One backup between 1 day and 7 days old
        - One backup between 5 days and 2 months old
        - One backup between 2 months and 3 months old
        If there is no backup for a specified timespan
        (e.g. because the last backup was done more than 2 weeks
        ago) the next older backup will be used for this timespan.
    </pre> </dd> 
<dt><b>--logFile</b>, <b>-l</b></dt> 
<dd> <pre>    log file (default is STDOUT)
    </pre> </dd> 
<dt><b>--plusLogStdout</b></dt> 
<dd> <pre>    if you specify a log file with --logFile you can
    additionally print the output to STDOUT with this flag
    </pre> </dd> 
<dt><b>--suppressTime</b></dt> 
<dd> <pre>    suppress output of time in logfile
    </pre> </dd> 
<dt><b>--maxFilelen</b>, <b>-m</b></dt> 
<dd> <pre>    maximal length of file, default = 1e6
    </pre> </dd> 
<dt><b>--noOfOldFiles</b>, <b>-n</b></dt> 
<dd> <pre>    number of old log files, default = 5
    </pre> </dd> 
<dt><b>--saveLogs</b></dt> 
<dd> <pre>    save log files with date and time instead of deleting the
    old (with [-noOfOldFiles])
    </pre> </dd> 
<dt><b>--compressWith</b></dt> 
<dd> <pre>    compress saved log files (e.g. with 'gzip -9')
    default is 'bzip2'
    </pre> </dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2003-2022 by Heinz-Josef Claes (see README). Published under the GNU General Public License v3 or any later version</p>
