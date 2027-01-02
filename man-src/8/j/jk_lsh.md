---
title: "jk_lsh(8)"
name: "jk_lsh"
section: "8"
letter: "j"
url: "/docs/linux/man/8-jk_lsh/"
description: "jk_lsh – a shell that limits the binaries it will execute"
---

<p>jk_lsh – a shell that limits the binaries it will execute</p>
 <h2>SYNOPSIS</h2>
<pre><code>jk_lsh -c command</code></pre><h2>DESCRIPTION</h2>
<p>The jailkit limited shell jk_lsh is not an interactive shell. jk_lsh will only execute commands that are passed during startup (e.g. /bin/sh -c command) and will deny to start all but explicitly allowed commands. All other commands, or regular shell access are denied. This can be used to restrict an account to a specific use. For example, jk_lsh can be used to make rsync-, cvs-, sftp- or scp-only accounts, or even an account that can start firefox or opera but nothing else.</p>
<p>The allowed actions are read from <i>/etc/jailkit/jk_lsh.ini</i> If you run jk_lsh inside a changed root jail, make sure jk_lsh.ini is present inside that chroot jail.</p>
 <h2>LIMITATIONS</h2>
<p>Some shells can process complex commandlines, such as command1 &amp;&amp; command2, or kill `ps |grep foo`. The limited shell jk_lsh cannot do anything like that, another shell should be used if you want enable such features. It is not planned to include this in any future version.</p>
 <h2>OPTIONS</h2>
<p>jk_lsh can do word expansion such as *.txt expanding to each file that ends with .txt. This is very useful when running rsync or scp with jk_lsh. Option allow_word_expansion should be set to 1 in order to allow this.</p>
<p>jk_lsh can also set environment variables. This is a comma separated list with key=value pairs.</p>
<p>Options can be set for a specific user, for the primary group of a user, or for all users in section DEFAULT.</p>
 <h2>EXAMPLE</h2>
<p>An example config file for user test or group test is shown below</p>
<pre>[DEFAULT]
executables = /usr/bin/scp, /usr/lib/sftp-server, /usr/bin/rsync
paths = /usr/bin/, /usr/lib
allow_word_expansion = 1
[test]
executables = /usr/bin/scp, /usr/lib/sftp-server
paths = /usr/bin/, /usr/lib
allow_word_expansion = 0
umask = 002
[group test]
executables = /usr/bin/rsync
paths = /usr/bin/
allow_word_expansion = 1
environment=TERM=linux,FOO=bar</pre>
<p>If user test has primary group test, however, he can not execute rsync in the above example. First the user section is checked, and only if no user section is found the primary group section is looked for, and only if no group section is found, the DEFAULT section is looked for. If no section is found, jk_lsh aborts.</p>
<p>The <b>executables</b> entry specifies all executables that jk_lsh will execute. The <b>paths</b> entry specifies in which directories jk_lsh will look for these executables if no path is specified. The PATH environment variable is ignored by jk_lsh. The <b>allow_word_expansion</b> if set to 1, will make jk_lsh do word expansion (*, ?, ~, $) using <b><a href="/docs/linux/man/3-wordexp/">wordexp</a>(3)</b> which is very useful for remote commands like <i>rsync server:./* .</i> or <i>scp server:somedir/* /tmp/</i> <b>umask</b> if you want a specific umask</p>
<p>The common way to use jk_lsh is to use it as default shell for those restricted accounts. It is recommended to run these accounts inside a changed root using <b>jk_chrootsh(8)</b></p>
 <h2>FILES</h2>
<p><i>/etc/jailkit/jk_lsh.ini</i> <i>/etc/passwd</i> <i>JAIL/etc/jailkit/jk_lsh.ini</i> <i>JAIL/etc/passwd</i></p>
 <h2>DIAGNOSTICS</h2>
<p>jk_lsh logs errors to syslog, so check your log files. If you run jk_lsh inside a changed root, you have to have a /dev/log in that changed root. See <b>jk_socketd(8)</b> for more information how to do this.</p>
 <h2>SEE ALSO</h2>
<p><b>jailkit(8)</b> <b>jk_check(8)</b> <b>jk_chrootlaunch(8)</b> <b>jk_chrootsh(8)</b> <b>jk_cp(8)</b> <b>jk_init(8)</b> <b>jk_jailuser(8)</b> <b>jk_lsh(8)</b> <b>jk_procmailwrapper(8)</b> <b>jk_socketd(8)</b> <b>jk_uchroot(8)</b> <b>jk_update(8)</b> <b><a href="/docs/linux/man/2-chroot/">chroot</a>(2)</b></p>
 <h2>COPYRIGHT</h2>
<p>Copyright (C) 2003, 2004, 2005, 2006, 2007, 2008, 2009, 2010 Olivier Sessink</p>
<p>Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p>
