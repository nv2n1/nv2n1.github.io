---
title: "jk_cp(8)"
name: "jk_cp"
section: "8"
letter: "j"
url: "/docs/linux/man/8-jk_cp/"
description: "jk_cp – a utility to copy files including permissions and libraries into a jail"
---

<p>jk_cp – a utility to copy files including permissions and libraries into a jail</p>
 <h2>SYNOPSIS</h2>
<p>jk_cp -j jail source</p><p>jk_cp -v -k -f -j jail source</p><h2>DESCRIPTION</h2>
<p>jk_cp will copy any file into a jail on the identical location, with identical permissions and (if required) including any required libraries. It will remove any set user id (setuid) or set group id (setgid) permissions from all files and directories copied.</p>
 <h2>EXAMPLE</h2>
<p>jk_cp -j /home/testchroot /usr/bin/cvs</p>
<p>will copy /usr/bin/cvs to /home/testchroot/usr/bin/cvs, and it will copy the libraries used by cvs also to the jail.</p>
<p>jk_cp -k -j /svr/testjail /usr/bin/firefox /usr/share/firefox</p>
<p>will hardlink /usr/bin/firefox and all files in /usr/share/firefox into jail /svr/testjail</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-j --jail</b></dt> 
<dd>The destination jail. If no jail is specified, the first argument is used as jail for backwards compatibility</dd> 
<dt><b>-f --force</b></dt> 
<dd>Force overwriting of existing files</dd> 
<dt><b>-k --hardlink</b></dt> 
<dd>Try to create hardlinks instead of copying the files. If linking fails it falls back to copying.</dd> 
<dt><b>-o --owner</b></dt> 
<dd>Retains the file ownership and group when copying files and directories.</dd> 
<dt><b>-v --verbose</b></dt> 
<dd>Will give verbose output</dd> 
<dt><b>-h --help</b></dt> 
<dd>The help screen  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>jailkit(8)</b> <b>jk_check(8)</b> <b>jk_chrootlaunch(8)</b> <b>jk_chrootsh(8)</b> <b>jk_init(8)</b> <b>jk_jailuser(8)</b> <b>jk_list(8)</b> <b>jk_lsh(8)</b> <b>jk_procmailwrapper(8)</b> <b>jk_socketd(8)</b> <b>jk_uchroot(8)</b> <b>jk_update(8)</b> <b><a href="/docs/linux/man/2-chroot/">chroot</a>(2)</b></p>
<p><b>jk_socketd(8)</b></p>
 <h2>COPYRIGHT</h2>
<p>Copyright (C) 2003, 2004, 2005, 2006, 2007, 2008, 2009, 2010 Olivier Sessink</p>
<p>Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p>
