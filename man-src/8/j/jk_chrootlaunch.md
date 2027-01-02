---
title: "jk_chrootlaunch(8)"
name: "jk_chrootlaunch"
section: "8"
letter: "j"
url: "/docs/linux/man/8-jk_chrootlaunch/"
description: "jk_chrootlaunch – a launcher that can start a daemon in a jail, with a specified uid and gid"
---

<p>jk_chrootlaunch – a launcher that can start a daemon in a jail, with a specified uid and gid</p>
 <h2>SYNOPSIS</h2>
<p>jk_chrootlaunch [-h] [-p pidfile ] [-u user] [-g group] -j jaildir -x executable -- [executable options]</p><p>jk_chrootlaunch [--help] [--pidfile= pidfile ] [--user user] [--group group] --jail jaildir --exec executable -- [executable options]</p><h2>DESCRIPTION</h2>
<p>This launcher can be used to start some other process inside a jail. That process is typically a daemon that cannot do <b><a href="/docs/linux/man/2-chroot/">chroot</a>(2)</b> itself. The process can optionally be started with a certain user ID or group ID. Optionally this utility can write a pidfile to some location.</p>
<p>This utility needs to make the <b><a href="/docs/linux/man/2-chroot/">chroot</a>(2)</b> call to jail the process, therefore it can only be started in a useful way by user root. Because you can break out of a jail with root privileges it is recommended to start the daemon as some other user and group using the --user and --group options. If this is not possible because that daemon needs root privileges as well (for example to open a port below 1024) the jail can perhaps delay a hacker, but it cannot prevent it.</p>
<p>There are several daemons that should not be started by jk_chrootlaunch. All daemons that do a <b><a href="/docs/linux/man/2-chroot/">chroot</a>(2)</b> themselves (for example jk_socketd, postfix and openvpn) can do it themselves much better. Daemons that need access to files on the real system (for example the samba smbd daemon) can also not be jailed, unless you can move all those files into the jail and do not need them on the real system.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-j --jail</b></dt> 
<dd>the directory to jail the process in</dd> 
<dt><b>-u --user</b></dt> 
<dd>the name or uid of the user to start the process as</dd> 
<dt><b>-g --group</b></dt> 
<dd>the name or gid of the group to start the process as</dd> 
<dt><b>-x --exec</b></dt> 
<dd>the executable to start</dd> 
<dt><b>--</b></dt> 
<dd>any options after the -- are passed to the executable  </dd>
</dl> <h2>EXAMPLE</h2>
<p>Suppose you want to start Apache inside a jail. Apache needs root privileges because it needs to open TCP port 80. But after opening port 80 it will start subprocesses as a regular user (for example user www-data). Therefore the subprocesses cannot break out of the jail. Apache can also write it's own pidfile, so we also don't need that option.</p>
<p>First we create the jail using <b>jk_init(8).</b> The apachectl program is a shell script, it also needs /bin/sh and /usr/bin/kill. We also have to copy these into the jail using <b>jk_cp(8).</b> Apache also needs its modules from /usr/lib/apache, copy those as well. Then we can start Apache:</p>
<p>jk_chrootlaunch -j /home/webjail -x /home/webjail/usr/sbin/apachectl -- start</p>
<p>There are some smarter ways to do this. You can remove the /bin/sh and /bin/kill executables from the jail if you edit the apachectl script, and add jk_chrootlaunch to the script itself.</p>
 <h2>DIAGNOSTICS</h2>
<p>jk_chrootlaunch logs errors to syslog, so check your log files. On most systems the command <b>grep jk_ /var/log/*</b> will give you the information you need.</p>
 <h2>SEE ALSO</h2>
<p><b>jailkit(8)</b> <b>jk_check(8)</b> <b>jk_chrootlaunch(8)</b> <b>jk_chrootsh(8)</b> <b>jk_cp(8)</b> <b>jk_init(8)</b> <b>jk_jailuser(8)</b> <b>jk_list(8)</b> <b>jk_lsh(8)</b> <b>jk_procmailwrapper(8)</b> <b>jk_socketd(8)</b> <b>jk_uchroot(8)</b> <b>jk_update(8)</b> <b><a href="/docs/linux/man/2-chroot/">chroot</a>(2)</b></p>
 <h2>COPYRIGHT</h2>
<p>Copyright (C) 2003, 2004, 2005, 2006, 2007, 2018 Olivier Sessink</p>
<p>Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p>
