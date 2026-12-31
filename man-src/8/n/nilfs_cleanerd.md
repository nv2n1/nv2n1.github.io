---
title: "nilfs_cleanerd(8)"
name: "nilfs_cleanerd"
section: "8"
letter: "n"
url: "/docs/linux/man/8-nilfs_cleanerd/"
description: "nilfs_cleanerd – NILFS2 garbage collector"
---

<p>nilfs_cleanerd – NILFS2 garbage collector</p> <h2>SYNOPSIS</h2>
<p>nilfs_cleanerd [-hV]</p><p>nilfs_cleanerd [options] device [directory]</p><h2>DESCRIPTION</h2>
<p><b>nilfs_cleanerd</b> is a system daemon which reclaims disk space of a NILFS2 file system found in <i>device</i>.</p>
<p>The optional <i>directory</i> argument specifies the mount point where the daemon operates. It must be an r/w-mount.</p>
<p>This program can be invoked either automatically by <b>mount.nilfs2</b>(8) or manually by an administrator. However, users are recommended to invoke <b>nilfs_cleanerd</b> through <b>mount.nilfs2</b>(8) or <b><a href="/docs/linux/man/8-mount/">mount</a></b>(8) and shutdown it through <b>umount.nilfs2</b>(8) or <b><a href="/docs/linux/man/8-umount/">umount</a></b>(8) in order to avoid state inconsistencies among administration tools.</p>
<p><b>nilfs_cleanerd</b> displays its process ID (pid) to standard output when it started.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Display version and exit.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display help message and exit.</dd> 
<dt><b>-c </b><i>file</i>, <b>--conf</b>=<i>file</i></dt> 
<dd>Specify configuration file.</dd> 
<dt><b>-p </b><i>interval</i>, <b>--protection-period</b>=<i>interval</i></dt> 
<dd>Override protection period with the specified number of seconds.</dd>
</dl> <h2>SIGNALS</h2>
<p><b>nilfs_cleanerd</b> reacts to a set of signals. You may send a signal to <b>nilfs_cleanerd</b> using the <i>PID</i> shown by the mount command (or in <i>/etc/mtab</i>):</p> <dl> 
<dt><b># mount -t nilfs2</b></dt> 
<dd>/dev/sdb1 on /nilfs type nilfs2 (rw,gcpid=<i>PID</i>) <br/> <b># kill -<i>SIGNAL</i> <i>PID</i></b></dd>
</dl> <dl> 
<dt><b>SIGHUP</b></dt> 
<dd>This lets <b>nilfs_cleanerd</b> perform a re-initialization. The configuration file (default is <i>/etc/nilfs_cleanerd.conf</i>) will be reread.</dd> 
<dt><b>SIGTERM</b></dt> 
<dd>The <b>nilfs_cleanerd</b> will exit cleanly.</dd> 
<dt><b>SIGUSR1, SIGUSR2</b></dt> 
<dd>Reserved for future use. These let <b>nilfs_cleanerd</b> die at present.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/etc/nilfs_cleanerd.conf</i></dt> 
<dd>Configuration file for <b>nilfs_cleanerd</b>. See <b>nilfs_cleanerd.conf</b>(5) for details.</dd>
</dl> <h2>AUTHOR</h2>
<p>Koji Sato</p> <h2>AVAILABILITY</h2>
<p><b>nilfs_cleanerd</b> is part of the nilfs-utils package and available from https://nilfs.sourceforge.io.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-nilfs/">nilfs</a></b>(8), <b>mount.nilfs2</b>(8), <b>umount.nilfs2</b>(8), <b>nilfs_cleanerd.conf</b>(5).</p>
