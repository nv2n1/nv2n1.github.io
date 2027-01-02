---
title: "storeBackupCheckSource(1)"
name: "storebackupchecksource"
section: "1"
letter: "s"
url: "/docs/linux/man/1-storebackupchecksource/"
description: "storeBackupCheckSource.pl – compares unchaged files in source with their md5 sums in the backup"
---

<p>storeBackupCheckSource.pl – compares unchaged files in source with their <br/> md5 sums in the backup</p> <h2>DESCRIPTION</h2>
<p>The tool is intended to find files in the source that might have changed over time without the users interaction or knowledge, for example by bit rot.</p>
<p>If a file is unchanged (same ctime, mtime, size) in the source directory compared to the backup, it:</p>
<p>- prints an ERROR message if the md5 sum differs</p>
<p>- prints a WARNING if permissions, uid or gid differs</p>
<p>- prints MISSING if file is not in the source directory (option -v)</p>
<p>- prints INFO if file is identical (option -v)</p> <h2>SYNOPSIS</h2>
<pre><code>    storeBackupCheckSource.pl -s sourceDir -b singleBackupDir [-v]
              [-w filePrefix]
              [--logFile
               [--plusLogStdout] [--suppressTime] [-m maxFilelen]
               [[-n noOfOldFiles] | [--saveLogs]]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>--sourceDir</b>, <b>-s</b></dt> 
<dd> <pre>    source directory of backup when running storeBackup.pl
    </pre> </dd> 
<dt><b>--singleBackupDir</b>, <b>-b</b></dt> 
<dd> <pre>    directory of the backup to compaire sourceDir with
    this must be *one* single backup directory
    (eg. 2012.08.08_02.00.11)
    </pre> </dd> 
<dt><b>--verbose</b>, <b>-v</b></dt> 
<dd> <pre>    also print positive messages (file is identical in source and backup)
    </pre> </dd> 
<dt><b>--wrongFileTables</b>, <b>-w</b></dt> 
<dd> <pre>    write filenames with detected faults in regular files for
    later bug fixing (not automated)
    parameter to this option is a file prefix
    eg. if the file prefix is '/tmp/bugsS-', the following files are
    generated:
    /tmp/bugsS-files.missing.txt
    /tmp/bugsS-md5sums.wrong.txt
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
<p>Copyright (c) 2012-2022 by Heinz-Josef Claes (see README). Published under the GNU General Public License v3 or any later version</p>
