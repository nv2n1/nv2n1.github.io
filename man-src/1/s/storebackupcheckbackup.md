---
title: "storeBackupCheckBackup(1)"
name: "storebackupcheckbackup"
section: "1"
letter: "s"
url: "/docs/linux/man/1-storebackupcheckbackup/"
description: "storeBackupCheckBackup.pl – checks if a file in the backup is missing or corrupted"
---

<p>storeBackupCheckBackup.pl – checks if a file in the backup is missing or corrupted</p> <h2>SYNOPSIS</h2>
<pre><code>        storeBackupCheckBackup.pl -c backupDir [-p number] [-i]
              [-w filePrefix] [--lastOfEachSeries] 
              [--includeRenamedBackups] [-T tmpdir]
              [--logFile
               [--plusLogStdout] [--suppressTime] [-m maxFilelen]
               [[-n noOfOldFiles] | [--saveLogs]]</code></pre><h2>DESCRIPTION</h2>
<p>The tool is intended to find files in the source that might have changed over time without the users interaction or knowledge, for example by bit rot.</p>
<p>IT calculates md5 sums from the files in the backup and compares them with md5 sums stored by storeBackup.pl. It so will recognize, if a file in the backup is missing or currupted. It only checks plain files, not special files or symbolic links.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--print</b></dt> 
<dd> <pre>    print configuration parameters and stop
    </pre> </dd> 
<dt><b>--checkDir</b>, <b>-c</b></dt> 
<dd> <pre>    backup or top of backups to check
    </pre> </dd> 
<dt><b>--backupRoot</b>, <b>-b</b></dt> 
<dd> <pre>    root of storeBackup tree, normally not needed
    </pre> </dd> 
<dt><b>--verbose</b>, <b>-v</b></dt> 
<dd> <pre>    generate statistics
    </pre> </dd> 
<dt><b>--parJobs</b>, <b>-p</b></dt> 
<dd> <pre>    number of parallel jobs, default = chosen automatically
    </pre> </dd> 
<dt><b>--lastOfEachSeries</b></dt> 
<dd> <pre>    only check the last backup of each series found
    </pre> </dd> 
<dt><b>--includeRenamedBackups</b>, <b>-i</b></dt> 
<dd> <pre>    include renamed backups into the check renamed backups must
    follow the convention &lt;backupDir&gt;-&lt;something&gt;
    </pre> </dd> 
<dt><b>--tmpdir</b>, <b>-T</b></dt> 
<dd> <pre>    directory for temporary files, default is &lt;/tmp&gt;
    </pre> </dd> 
<dt><b>--wrongFileTables</b>, <b>-w</b></dt> 
<dd> <pre>    write filenames with detected faults in regular files for
    later bug fixing (not automated)
    parameter to this option is a file prefix
    eg. if the file prefix is '/tmp/bugsB-', the following files are
    generated:
    /tmp/bugsB-files.missing.txt
    /tmp/bugsB-md5sums.missing.txt
    /tmp/bugsB-md5sums.wrong.txt
    if you change option tmpdir to something else, this value will be
    used here instead of /tmp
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
</dl> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2008-2022 by Heinz-Josef Claes (see README) Published under the GNU General Public License v3 or any later version</p>
