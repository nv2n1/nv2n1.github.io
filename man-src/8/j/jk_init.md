---
title: "jk_init(8)"
name: "jk_init"
section: "8"
letter: "j"
url: "/docs/linux/man/8-jk_init/"
description: "jk_init – a utility to quicky create functional jail directories"
---

<p>jk_init – a utility to quicky create functional jail directories</p>
 <h2>SYNOPSIS</h2>
<p>jk_init -j jail section</p><p>jk_init -v -f -k -j jail section</p><h2>DESCRIPTION</h2>
<p>It is not an easy task to setup a jail (a changed root) in a functional way. If you want the user to be able to run cvs for example, it will not work to simply copy the cvs binary into the users jail. You will find that cvs needs libraries as well. cvs also needs the /dev/null device. Finally you need something to start cvs: you need a shell too. And the shell might need files like /etc/passwd and /etc/nsswitch.conf.</p>
<p>With jk_init you can automate these tasks. You can create a section in the configfile <i>/etc/jailkit/jk_init.ini</i> that has all the files, directories and devices, and you can use jk_init to setup such a jail with a single command. The default configfile has examples for cvs, sftp, scp, rsync and more for Debian and Ubuntu Linux. For other operating systems the defaults might need some (minor) updates.</p>
 <h2>EXAMPLE</h2>
<p>An example configfile section might look like this:</p>

<pre>[jk_lsh]
comment = Jailkit limited shell
paths = /usr/sbin/jk_lsh, /etc/jailkit/jk_lsh.ini
users = root
groups = root
need_logsocket = 1
includesections = uidbasics
[sftp]
comment = ssh secure ftp with Jailkit limited shell
paths = /usr/lib/sftp-server
includesections = netbasics, uidbasics
devices = /dev/urandom, /dev/null
emptydirs = /svr</pre>
<p>The <b>comment</b> entry specifies the comment that is shown if jk_init option -l or --list is used. The <b>paths</b> entry specifies which files and directories need to be copied into the jail. Executables and libraries are checked for any required libraries, and these requirements are copied too. All files are created with user root as owner. The <b>paths_w_owner</b> entry specifies which paths need to be copied with their current ownership. This can be used to copy files that need to be writable by a server process that does not run as user root (for example database files). The <b>users</b> and <b>groups</b> entries specify which users and groups that need to be present in &lt;jail&gt;/etc/passwd. If the <b>need_logsocket</b> entry is set to &quot;1&quot; the <i>jk_socketd.ini</i> file is modified to include a <i>/dev/log</i> socket in this jail. The <b>devices</b> entry specifies which devices are required in the jail. The <b>includesections</b> entry specifies which other sections need to be processed as well when processing the current section. In the above example, the jk_lsh section is automatically included if the sftp section is processed. Finally the <b>emptydirs</b> entry specifies which directories to create as empty directories. This can be useful to create for example mountpoints in the jail.</p>
 <h2>DEPRECATED CONFIGFILE ENTRIES</h2>
<p>The entries <b>executables</b> , <b>regularfiles</b> , <b>directories</b> and <b>libraries</b> are all replaced by the entry <b>paths.</b> They are still supported, but are handled similar to the paths entry.</p>
 <h2>LIMITATIONS</h2>
<p>Many unix like operating systems install files in different locations. The default jk_init config file has defaults taken from Debian and Ubuntu. The default config file may not work on other platforms. You probably need to customise jk_init.ini for your platform and your applications.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-f --force</b></dt> 
<dd>Force overwriting of existing files</dd> 
<dt><b>-v --verbose</b></dt> 
<dd>Will give verbose output</dd> 
<dt><b>-k --hardlink</b></dt> 
<dd>Try to create hardlinks instead of copying the files</dd> 
<dt><b>-c configfile --configfile=configfile</b></dt> 
<dd>Use alternative configfile</dd> 
<dt><b>-l --list</b></dt> 
<dd>List available sections in the config file</dd> 
<dt><b>-j --jail &lt;jail&gt;</b></dt> 
<dd>Specify the jail directory to operate on.</dd> 
<dt><b>-h --help</b></dt> 
<dd>The help screen  </dd>
</dl> <h2>FILES</h2>
<p><i>/etc/jailkit/jk_init.ini</i></p>
 <h2>SEE ALSO</h2>
<p><b>jailkit(8)</b> <b>jk_check(8)</b> <b>jk_chrootlaunch(8)</b> <b>jk_chrootsh(8)</b> <b>jk_cp(8)</b> <b>jk_jailuser(8)</b> <b>jk_list(8)</b> <b>jk_lsh(8)</b> <b>jk_procmailwrapper(8)</b> <b>jk_socketd(8)</b> <b>jk_uchroot(8)</b> <b>jk_update(8)</b> <b><a href="/docs/linux/man/2-chroot/">chroot</a>(2)</b> <b><a href="/docs/linux/man/1-ldd/">ldd</a>(1)</b> <b><a href="/docs/linux/man/1-mknod/">mknod</a>(1)</b> <b><a href="/docs/linux/man/1-ln/">ln</a>(1)</b> <b><a href="/docs/linux/man/1-chmod/">chmod</a>(1)</b> <b><a href="/docs/linux/man/1-mkdir/">mkdir</a>(1)</b></p>
 <h2>COPYRIGHT</h2>
<p>Copyright (C) 2003, 2004, 2005, 2006, 2007, 2008, 2009, 2010 Olivier Sessink</p>
<p>Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p>
