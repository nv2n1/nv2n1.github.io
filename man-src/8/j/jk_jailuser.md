---
title: "jk_jailuser(8)"
name: "jk_jailuser"
section: "8"
letter: "j"
url: "/docs/linux/man/8-jk_jailuser/"
description: "jk_jailuser – a utility to put an existing user in a jail"
---

<p>jk_jailuser – a utility to put an existing user in a jail</p>
 <h2>SYNOPSIS</h2>
<p>jk_jailuser [OPTIONS] &lt;username&gt; [more usernames]</p><p>jk_jailuser --jail=/path/to/jail &lt;username&gt;</p><h2>DESCRIPTION</h2>
<p>The jk_jailuser utility will change the shell of an existing user &lt;username&gt; to jk_chrootsh and change the home directory to &lt;jail&gt;/./&lt;previous-home-directory&gt;, and it will add the user to &lt;jail&gt;/etc/passwd. On *BSD systems this is &lt;jail&gt;/etc/master.passwd and pwd_mkdb is used to generate the other password files.</p>
<p>The jk_jailuser utility will abort if the &lt;jail&gt;/etc/passwd file is missing, or if the shell is missing in the jail.</p>
<p>If &lt;previous-home-directory&gt; was already inside the jail, a /./ separator is placed on the correct location in the path. If the previous home directory was not in the jail, it is changed. In interactive mode you are asked if you want to move the contents. In non-interactive mode the contents are only moved if the --move option is specified.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-j --jail=</b>jail</dt> 
<dd>The jail directory to use. This jail should exist, and should have at least &lt;jail&gt;/etc/passwd</dd> 
<dt><b>-v --verbose</b></dt> 
<dd>Will give verbose output</dd> 
<dt><b>-h --help</b></dt> 
<dd>The help screen</dd> 
<dt><b>-m --move</b></dt> 
<dd>Move the contents of the home directory inside the jail. If in interactive mode, jk_jailuser will ask if the directory should be moved if that is necessary. In non-interactive mode this option is disabled by default.</dd> 
<dt><b>-n --noninteractive</b></dt> 
<dd>No user interaction.</dd> 
<dt><b>-s --shell=</b>shell</dt> 
<dd>The shell to use inside the jail. Defaults to /usr/sbin/jk_lsh  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>jailkit(8)</b> <b>jk_check(8)</b> <b>jk_chrootlaunch(8)</b> <b>jk_chrootsh(8)</b> <b>jk_cp(8)</b> <b>jk_init(8)</b> <b>jk_list(8)</b> <b>jk_lsh(8)</b> <b>jk_procmailwrapper(8)</b> <b>jk_socketd(8)</b> <b>jk_uchroot(8)</b> <b>jk_update(8)</b> <b><a href="/docs/linux/man/2-chroot/">chroot</a>(2)</b> <b><a href="/docs/linux/man/8-usermod/">usermod</a>(8)</b></p>
 <h2>COPYRIGHT</h2>
<p>Copyright (C) 2003, 2004, 2005, 2006, 2007, 2008, 2009, 2010 Olivier Sessink</p>
<p>Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p>
