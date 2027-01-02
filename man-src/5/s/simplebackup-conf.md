---
title: "simplebackup.conf(5)"
name: "simplebackup-conf"
section: "5"
letter: "s"
url: "/docs/linux/man/5-simplebackup-conf/"
description: "simplebackup.conf – configuration file for simplebackup(1)"
---

<p><b>simplebackup.conf</b> - configuration file for <i>simplebackup</i>(1)</p> <h2>DESCRIPTION</h2>
<p>This file contains the configuration for the backups done by <i>simplebackup</i>(1).</p> <h2>SYNTAX</h2>
<p>This file is a <i><a href="/docs/linux/man/1-bash/">bash</a></i>(1) shell script. It is used to set some shell variables and a shell function that are used by the backup script. Be careful in what you write here: the configuration file is sourced and all commands within are executed on the beginning of a backup.</p> <h2>VARIABLES</h2>
<dl> 
<dt><i>SILENT</i></dt> 
<dd>If set to <i>true</i>, simplebackup will print only errors and warnings.  </dd> 
<dt><i>TARGETDIR</i></dt> 
<dd>This is the directory where the backup is written to. Be sure to have enough free disk space here.  </dd> 
<dt><i>WORKDIR</i></dt> 
<dd>This is the directory where the backup is prepared. Disk space needed here is the sum of all data to be backed up. This directory will be deleted on startup, so don't point to anyting important.  </dd> 
<dt><i>BACKUPDIRS</i></dt> 
<dd>These paths and their subdirectories are to be backed up while crossing file system boundaries. Use : to separate multiple paths.  </dd> 
<dt><i>BACKUPDIRS_ONEFS</i></dt> 
<dd>These paths and their subdirectories are to be backed up. No file system boundaries will be crossed. Use : to separate multiple paths.  </dd> 
<dt><i>NAME</i></dt> 
<dd>This is the name of the backup. It is later prepended with a timestamp.  </dd> 
<dt><i>LOCKFILE</i></dt> 
<dd>This lockfile is used to detect another running backup. You can run multiple different backups in parallel by using different lockfiles in different configurations.  </dd> 
<dt><i>NICELEVEL</i></dt> 
<dd>Nice level to run with. 20 is low priority, 0 is normal, -20 is high priority (only root can do this).  </dd> 
<dt><i>CHROOT</i></dt> 
<dd>Chroot path. If you want to backup another system that is reachable via your file system, you have to point this variable to the other system's root directory. Leave empty for normal operation.</dd>
</dl> <h2>FUNCTIONS</h2>
<dl> 
<dt><i>extracommands()</i></dt> 
<dd>These commands are executed before the backup. Here you can dump databases, save your partition layout etc. Put additional files to be backed up into <i>$WORKDIR</i> or subdirectories thereof. <i>extracommand()</i> is executed before entering a possible <i>$CHROOT</i>.  </dd> 
<dt><i>postcopy()</i></dt> 
<dd>These commands are executed after copying all files into the <i>$WORKDIR</i>, but before putting them into the backup archive. If some files need to be excluded from the <i>$BACKUPDIRS</i> then delete them here. <i>postcopy()</i> is executed outside a possible <i>$CHROOT</i>.  </dd> 
<dt><i>postbackup()</i></dt> 
<dd>These commands are executed after the backup. The new backup filename is available as $BACKUPFILE.</dd>
</dl> <h2>SEE ALSO</h2>
<p><i>simplebackup</i>(1), <i>expirebackups</i>(1)</p> <h2>AUTHOR</h2>
<p>simplebackup was written by Christian Garbs &lt;<i>mitch@cgarbs.de</i>&gt;.</p> <h2>COPYRIGHT</h2>
<p>simplebackup is licensed under GNU GPL v2 or later</p>
