---
title: "jk_uchroot(8)"
name: "jk_uchroot"
section: "8"
letter: "j"
url: "/docs/linux/man/8-jk_uchroot/"
description: "jk_uchroot – grant regular users the right to change root into certain directories"
---

<p>jk_uchroot – grant regular users the right to change root into certain directories</p>
 <h2>SYNOPSIS</h2>
<pre><code>jk_uchroot -j &lt;jail&gt; -x &lt;executable&gt;</code></pre><h2>DESCRIPTION</h2>
<p>jk_uchroot can be used to give regular users access to the chroot() system call in a safe way. jk_uchroot will only grant chroot into a jail if the configuration file lists this user and jail combination. jk_uchroot will furthermore only grant access if the chroot jail is safe. Safe means that it is owned by uid 0 gid 0 and not writable for others, including the system directories such as /bin, /lib, /dev/, /sbin, and /usr.</p>
<p>jk_uchroot needs certain elevated privileges to make the <b><a href="/docs/linux/man/2-chroot/">chroot</a>(2)</b> system call. Therefore it is setuid root. It will drop its root privileges immediately after making the chroot() system call. Since Jailkit 2.8 jk_uchroot may also use the CAP_SYS_CHROOT capability on systems that support capabilities, and then the setuid bit can be removed.</p>

<pre>[john]
allowed_jails = /srv/johnjail, /srv/commonjail
skip_injail_passwd_check = 1
[group users]
allowed_jails = /srv/commonjail
skip_injail_passwd_check = 1
</pre>
<p>In the above example jk_uchroot is configured not to check if the user exists in the /etc/passwd file in the jails.</p>
 <h2>FILES</h2>
<p><i>/etc/jailkit/jk_uchroot.ini</i></p>
 <h2>DIAGNOSTICS</h2>
<p>jk_uchroot logs everything to syslog, please check the log files. Logging is sent to the LOG_AUTH facility with levels LOG_ERR and LOG_CRIT for critical errors, LOG_NOTICE for non-critical errors, and LOG_INFO for normal events. On most systems the command <b>grep jk_ /var/log/*</b> will give you the information you need.</p>
 <h2>SEE ALSO</h2>
<p><b>jailkit(8)</b> <b>jk_check(8)</b> <b>jk_chrootlaunch(8)</b> <b>jk_chrootsh(8)</b> <b>jk_cp(8)</b> <b>jk_init(8)</b> <b>jk_jailuser(8)</b> <b>jk_list(8)</b> <b>jk_lsh(8)</b> <b>jk_procmailwrapper(8)</b> <b>jk_socketd(8)</b> <b>jk_update(8)</b> <b><a href="/docs/linux/man/2-chroot/">chroot</a>(2)</b> <b>syslogd(8)</b></p>
 <h2>COPYRIGHT</h2>
<p>Copyright (C) 2003, 2004, 2005, 2006, 2007, 2018 Olivier Sessink</p>
<p>Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p>
