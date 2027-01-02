---
title: "jk_list(8)"
name: "jk_list"
section: "8"
letter: "j"
url: "/docs/linux/man/8-jk_list/"
description: "jk_list – a utility to list all processes in a chroot jail"
---

<p>jk_list – a utility to list all processes in a chroot jail</p>
 <h2>SYNOPSIS</h2>
<p>jk_list</p><p>jk_list -w</p><h2>DESCRIPTION</h2>
<p>jk_list will show all processes that are running in a chroot jail, which jail they are running in, and which user is running the process.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-w</b></dt> 
<dd>Show wide listing (does not abbreviate commandline options)  </dd>
</dl> <h2>BUGS</h2>
<p>Currently jk_list needs a /proc filesystem to function, and is therefore unlikely to function on operating systems that do not have a /proc filesystem</p>
 <h2>SEE ALSO</h2>
<p><b>jailkit(8)</b> <b>jk_check(8)</b> <b>jk_chrootlaunch(8)</b> <b>jk_chrootsh(8)</b> <b>jk_cp(8)</b> <b>jk_init(8)</b> <b>jk_jailuser(8)</b> <b>jk_lsh(8)</b> <b>jk_procmailwrapper(8)</b> <b>jk_socketd(8)</b> <b>jk_uchroot(8)</b> <b>jk_update(8)</b> <b><a href="/docs/linux/man/2-chroot/">chroot</a>(2)</b></p>
 <h2>COPYRIGHT</h2>
<p>Copyright (C) 2003, 2004, 2005, 2006, 2007, 2008, 2009, 2010 Olivier Sessink</p>
<p>Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p>
