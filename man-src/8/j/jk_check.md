---
title: "jk_check(8)"
name: "jk_check"
section: "8"
letter: "j"
url: "/docs/linux/man/8-jk_check/"
description: "jk_check – a utility that will check a jail for security problems"
---

<p>jk_check – a utility that will check a jail for security problems</p>
 <h2>SYNOPSIS</h2>
<p>jk_check jail</p><p>jk_check -v -c configfile jail</p><h2>DESCRIPTION</h2>
<p>jk_check will run several tests on all files and directories in a jail. The tests are:</p>
<p>-test for setuid (set user id) or setgid (set group id) files</p>
<p>-test for file modifications, using an MD5 checksum on the file in the jail and the same file in the real root</p>
<p>-test for group writable or world writable directories</p>
<p>-test for matching user information in the jail and on the real system</p>
<p>It will test directories based on the config file <i>/etc/jailkit/jk_check.ini</i> but also based on jail patterns (dir/./dir) found in the home directories in <i>/etc/passwd</i></p>
 <h2>EXAMPLE</h2> <h3>Minimal configfile</h3>
<p>The most minimal configuration looks like:</p>

<pre>[/home/testchroot]</pre>
<p>This will include all the files and directories in /home/testchroot for testing.</p>
 <h3>More extended configfile</h3>
<p>Often you want to ignore some tests on some directories, the following configfile shows some examples:</p>

<pre>[/home/testchroot]
ignorepatheverywhere =
ignorepathoncompare = /home/testchroot/home, /home/testchroot/etc
ignorewritableforgroup = /home/testchroot/home
ignorewritableforothers = /home/testchroot/home/tmp
ignoresetuidexecuteforuser = /home/testchroot/usr/bin/smbmnt
ignoresetuidexecuteforgroup = /home/testchroot/usr/bin/smbmnt
ignoresetuidexecuteforothers =</pre>
<p><b>ignorepatheverywhere</b></p>
<p>no single test is performed in these directories. You should not use this option unless you what you are doing.</p><p><b>ignorepathoncompare</b></p><p>files in listed directories are not compared with their non-jail counterparts. Useful for directories like /etc/ and /home/ where you know you'll have different files inside the jail and outside the jail</p><p><b>ignorewritableforgroup</b></p><p>listed directories that are writable for the group are not reported</p><p><b>ignorewritableforothers</b></p><p>listed directories that are writable for others are not reported</p><p><b>ignoresetuidexecuteforuser</b></p><p>ignore the setuid bit on a file that is executable for a user, a file with -rws------ permissions that is. Use with care! Remember that user root can break out of a jail, therefore any program running with root privileges is theoretically capable of breaking out of the jail!</p><p><b>ignoresetuidexecuteforgroup</b></p><p>ignore the setuid bit for a file that is executable for the group, a file with -rws--x--- permissions that is.</p><p><b>ignoresetuidexecuteforothers</b></p><p>ignore the setuid bit for a file that is executable for others, a file with -rws--x--x permissions that is</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-v</b></dt> 
<dd>Will give verbose output</dd> 
<dt><b>-c configfile</b></dt> 
<dd>Use alternative configfile</dd> 
<dt><b>-h</b></dt> 
<dd>The help screen  </dd>
</dl> <h2>FILES</h2>
<p><i>/etc/jailkit/jk_check.ini</i></p>
 <h2>SEE ALSO</h2>
<p><b>jailkit(8)</b> <b>jk_chrootlaunch(8)</b> <b>jk_chrootsh(8)</b> <b>jk_cp(8)</b> <b>jk_init(8)</b> <b>jk_jailuser(8)</b> <b>jk_list(8)</b> <b>jk_lsh(8)</b> <b>jk_procmailwrapper(8)</b> <b>jk_socketd(8)</b> <b>jk_uchroot(8)</b> <b>jk_update(8)</b> <b><a href="/docs/linux/man/2-chroot/">chroot</a>(2)</b></p>
 <h2>COPYRIGHT</h2>
<p>Copyright (C) 2003, 2004, 2005, 2006, 2007, Olivier Sessink</p>
<p>Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p>
