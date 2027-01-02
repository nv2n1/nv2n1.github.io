---
title: "storeBackupMount(1)"
name: "storebackupmount"
section: "1"
letter: "s"
url: "/docs/linux/man/1-storebackupmount/"
description: "Mounts file systems (defined in /etc/fstab) and starts storeBackup related programs if you use command line, the order of execution depends on the order of the --storeBackup* options if you use the configuration..."
---

<p>Mounts file systems (defined in /etc/fstab) and starts storeBackup related programs if you use command line, the order of execution depends on the order of the --storeBackup* options if you use the configuration file, the oder of execution depends on option 'orderOfExecution'</p> <h2>SYNOPSIS</h2>
<pre><code>        storeBackupMount.pl --help
or
        storeBackupMount.pl -g configFile
or
        storeBackupMount.pl -f configFile
or
        storeBackupMount.pl [-s servers] [-d] [-l logFile
               [--suppressTime] [-m maxFilelen]
               [[-n noOfOldFiles] | [--saveLogs]]
               [--compressWith compressprog]]
            [--storeBackup storeBackup-Params]
            [--storeBackupUpdateBackup storeBackupUpdateBackup-Params]
            [--storeBackupCheckBackup storeBackupCheckBackup-Params]
            [--storeBackupCheckSource storeBackupCheckSource-Params]
            [--storeBackupDel storeBackupDel-Params]
            [--printAndStop] [-k killTime] [-T tmpdir] [mountPoints...]</code></pre><h2>DESCRIPTION</h2>
<p>This script does the following:</p>
<dl> 
<dt>- checks an nfs server with ping</dt> 
 
<dt>- mounts that server via a list of mount points</dt> 
 
<dt>- starts storeBackup (with a config file)</dt> 
 
<dt>- umounts that server</dt> 

</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd> <pre>    show this help
    </pre> </dd> 
<dt><b>--generate</b>, <b>-g</b></dt> 
<dd> <pre>    generate a template of the configuration file
    </pre> </dd> 
<dt><b>--file</b>, <b>-f</b></dt> 
<dd> <pre>    configuration file (instead of or additionally to options
    on command line)
    </pre> </dd> 
<dt><b>--servers</b>, <b>-s</b></dt> 
<dd> <pre>    name(s) or ip address(es) of the nfs server(s)
    This option can be repeated multiple times
    </pre> </dd> 
<dt><b>--debug</b>, <b>-d</b></dt> 
<dd> <pre>    generate some debug messages
    </pre> </dd> 
<dt><b>--logFile</b>, <b>-l</b></dt> 
<dd> <pre>    logFile for this process.
    default is STDOUT.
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
<dd> <pre>    compress saved log files (e.g. with 'gzip -9')
    default is 'bzip2'
    This parameter is parsed like a line in the configuration
    file and normally has to be quoted.
    </pre> </dd> 
<dt><b>--storeBackup</b></dt> 
<dd> <pre>      run storeBackup.pl
      use this parameter as options for storeBackup.pl
      This parameter is parsed like the line in the
      configuration file and normally has to be quoted,
      eg. '-f stbu.conf'
    </pre> </dd> 
<dt><b>--storeBackupUpdateBackup</b></dt> 
<dd> <pre>      run storeBackupUpdateBackup.pl
      use this parameter as options for storeBackupUpdateBackup.pl
      This parameter is parsed like the line in the
      configuration file and normally has to be quoted,
      eg. '-b /backupDir'
    </pre> </dd> 
<dt><b>--storeBackupCheckBackup</b></dt> 
<dd> <pre>      run storeBackupCheckBackup.pl
      use this parameter as options for storeBackupCheckBackup.pl
      This parameter is parsed like the line in the
      configuration file and normally has to be quoted,
      eg. '-c /backupDir'
    </pre> </dd> 
<dt><b>--storeBackupCheckSource</b></dt> 
<dd> <pre>      run storeBackupCheckSource.pl
      use this parameter as options for storeBackupCheckSource.pl
      This parameter is parsed like the line in the
      configuration file and normally has to be quoted,
      eg. '-s /home/bob -b /backupDir'
    </pre> </dd> 
<dt><b>--storeBackupDel</b></dt> 
<dd> <pre>      run storeBackupDel.pl
      use this parameter as options for storeBackupDel.pl
      This parameter is parsed like the line in the
      configuration file and normally has to be quoted,
      eg. '-f stbu.conf'
    </pre> </dd> 
<dt><b>--printAndStop</b>, <b>-p</b></dt> 
<dd> <pre>      print options and stop processing
    </pre> </dd> 
<dt><b>--killTime</b> <b>-k</b></dt> 
<dd> <pre>    time until any of the programs started will be killed.
    default is 365 days.
    the time range has to be specified in format 'dhms', e.g.
    10d4h means 10 days and 4 hours
    </pre> </dd> 
<dt><b>--tmpdir</b>, <b>-T</b></dt> 
<dd> <pre>    directory for temporary files, default is &lt;/tmp&gt;
    </pre> </dd> 
<dt><i>mountPoints</i></dt> 
<dd> <pre>    List of mount points needed to perform the backup.
    This must be a list of paths which have to be
    defined in /etc/fstab.
    -
    if you add 'ro,' or 'rw,' to the beginning of a mount
    point, you can overwrite that option set in /etc/fstab
    example:
    ro,/fileSystemToRead
       will mount /fileSystemToRead read only, even if the
       corresponding entry in /etc/fstab mounts is read/write
    only root is allowed to use this feature!
    </pre> </dd>
</dl> <h2>EXIT STATUS</h2>
<dl> 
<dt>0 -&gt; everything is ok</dt> 
 
<dt>1 -&gt; error from called program</dt> 
 
<dt>2 -&gt; error from storeBackupMount</dt> 
 
<dt>3 -&gt; error from both programs</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004-2022 by Heinz-Josef Claes (see README). Published under the GNU General Public License v3 or any later version</p>
