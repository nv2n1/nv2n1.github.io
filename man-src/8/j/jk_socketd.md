---
title: "jk_socketd(8)"
name: "jk_socketd"
section: "8"
letter: "j"
url: "/docs/linux/man/8-jk_socketd/"
description: "jk_socketd – a daemon to create a rate-limited /dev/log socket inside a chroot"
---

<p>jk_socketd – a daemon to create a rate-limited /dev/log socket inside a chroot</p>
 <h2>SYNOPSIS</h2>
<p>jk_socketd</p><p>jk_socketd -p pidfile -n</p><p>jk_socketd --pidfile= pidfile --nodetach</p><h2>DESCRIPTION</h2>
<p>The jailkit socket daemon creates a rate-limited /dev/log socket inside a jail according to <i>/etc/jailkit/jk_socketd.ini</i> and writes all data eventually to syslog using the real <i>/dev/log</i> Programs like jk_lsh and also many daemons need a /dev/log socket to do logging to syslog.</p>
<p>jk_socketd is an alternative for syslog to create /dev/log inside the jail (see your syslog manual how to accomplish this). However, if you are worrying about an attacker disrupting normal system operation by filling your logs you should use jk_socketd. jk_socketd can limit the number of bytes written trough the socket. If the logging is limited by jk_socketd, processes that run inside the jail will be slowed down if they try to use the logging service. If you expect a high logging rate in a jail, it is recommended to use syslog to create the socket in the jail instead of jk_socketd.</p>
<p>On (Open)Solaris /dev/log is not a socket and therefore jk_socketd will not function. On (Open)Solaris you should create the devices <i>/dev/log</i> and <i>/dev/conslog</i> in the jail to enable logging inside the jail.</p>
<p>The rate limiting is done based on three parameters, the base, the peak and the interval. The interval is the number of seconds that jk_socketd will use to count up to the number of bytes. The base and peak are both a number in bytes.</p>
<p>A socket is normally only allowed to have base bytes going trough per interval seconds. Only if in the previous interval the number of bytes has been lower than base, peak number of bytes is allowed. So a peak can only happen if the previous interval has been lower than base.</p>
<p>The config file consists of several entries where each entry looks like this:</p>

<pre>[/home/testchroot/dev/log]
base = 512
peak = 2048
interval = 5.0</pre>
<p>The title of the section is the socket to be created. The directory to create the socket in should exist.</p>
 <h3>Security</h3>
<p>The jailkit socket daemon will change to user nobody and will chroot() into an empty dir once all sockets are opened. If the /dev/log socket is closed by the syslog daemon (for example during log rotation), <b>jk_socketd needs a restart</b> to open it again.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-n --nodetach</b></dt> 
<dd>do not detach from the terminal and print debugging output</dd> 
<dt><b>-p pidfile --pidfile=pidfile</b></dt> 
<dd>write PID to pidfile</dd> 
<dt><b>-h --help</b></dt> 
<dd>show help screen</dd> 
<dt><b>--socket=/path/to/socket</b></dt> 
<dd>do not read ini file, create specific socket</dd> 
<dt><b>--base=integer</b></dt> 
<dd>message rate limit (in bytes) per interval for socket specified by --socket</dd> 
<dt><b>--peak=integer</b></dt> 
<dd>message rate limit peak (in bytes) for socket specified by --socket</dd> 
<dt><b>--interval=float</b></dt> 
<dd>message rate limit interval in seconds for socket specified by --socket  </dd>
</dl> <h2>FILES</h2>
<p><i>/etc/jailkit/jk_socketd.ini</i></p>
 <h2>DIAGNOSTICS</h2>
<p>jk_socketd logs errors to syslog, so check your log files</p>
<p>otherwise run jk_socketd -n and it will not detach from the terminal, and it will print some debugging output.</p>
 <h2>SEE ALSO</h2>
<p><b>jailkit(8)</b> <b>jk_check(8)</b> <b>jk_chrootlaunch(8)</b> <b>jk_chrootsh(8)</b> <b>jk_cp(8)</b> <b>jk_init(8)</b> <b>jk_jailuser(8)</b> <b>jk_list(8)</b> <b>jk_lsh(8)</b> <b>jk_procmailwrapper(8)</b> <b>jk_uchroot(8)</b> <b>jk_update(8)</b> <b><a href="/docs/linux/man/2-chroot/">chroot</a>(2)</b> <b>syslogd(8)</b></p>
 <h2>COPYRIGHT</h2>
<p>Copyright (C) 2003, 2004, 2005, 2006, 2007, 2008, 2009, 2010, 2011, 2012 Olivier Sessink</p>
<p>Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p>
