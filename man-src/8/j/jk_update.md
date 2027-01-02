---
title: "jk_update(8)"
name: "jk_update"
section: "8"
letter: "j"
url: "/docs/linux/man/8-jk_update/"
description: "jk_update – a utility to update and cleanup a jail according to changes on the real system"
---

<p>jk_update – a utility to update and cleanup a jail according to changes on the real system</p>
 <h2>SYNOPSIS</h2>
<p>jk_update -j &lt;jail&gt;</p><p>jk_update -c &lt;section of configfile&gt;</p><p>jk_update -v -d -k -j &lt;jail&gt; -s &lt;file to skip&gt; &lt;dir to scan for updates&gt;</p><p>jk_update --verbose --dry-run --hardlink --jail=&lt;jail&gt; --skip=&lt;file to skip&gt; &lt;dir to scan for updates&gt;</p><h2>DESCRIPTION</h2>
<p>jk_update will compare the files in a jail with the corresponding files on the real system. If the corresponding file on the real system is newer, and the file on the real system is different, the file from the real system will be copied to the jail including any required libraries just like jk_cp would do. Files that do not exist on the real system will be deleted in the jail.</p>
<p>jk_update works well to pass security updates on the real system to a jail. jk_update does not work well with larger upgrades on the real system. In that case files are often replaced by other files in which case jk_update will delete the old file but not copy the new file.</p>
 <h3>Avoid unwanted updates or cleanups</h3>
<p>To avoid unwanted updates, or to avoid files being deleted, files or directories can be skipped by jk_update, either by specifying them on the commandline or by specifying them in the configfile.</p>
 <h3>Directories to include in the update</h3>
<p>By default jk_update will scan /usr, /bin, /opt, and /lib for updates. If one or more arguments is passed as directories to update, these default directories are not scanned, unless they are part of the arguments. The default directories can also be set in the config file.</p>
<p><b>jk_update -j &lt;jail&gt;</b> will scan &lt;jail&gt;/usr, &lt;jail&gt;/bin, &lt;jail&gt;/opt, and &lt;jail&gt;/lib, while <b>jk_update -j &lt;jail&gt; /bin</b> will only scan &lt;jail&gt;/bin</p>
 <h2>EXAMPLE</h2>
<p>An example configfile could look like this:</p>

<pre>[/home/testchroot]
skips = /usr/bin/myscript
hardlinks = 1
directories = /usr, /bin, /lib
[/home/otherjail]
skips = /usr/share/firefox, /usr/bin/firefox, /usr/lib/firefox</pre>
<p>where the options have the following meaning:</p>
<p><b>skips</b></p>
<p>the files and directories to skip</p><p><b>hardlinks</b></p><p>a boolean whether to use hardlinks (1) or copy the files (0)</p><p><b>directories</b></p><p>specifies the directories to include in the update.</p>
 <h2>WARNING</h2>
<p>If you have changed files in the jail, it is recommended to do a &quot;dry run&quot; first and see what jk_update will do. jk_update does now know if a file is manually changed or not. If a file in the jail is older and different from the file on the real system it is updated. If a file in the jail does not have an equivalent on the real system it is deleted. Use the skip option to exclude any files that you changed or added manually.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-v --verbose</b></dt> 
<dd>Will give verbose output</dd> 
<dt><b>-h --help</b></dt> 
<dd>The help screen</dd> 
<dt><b>-c &lt;section in configfile&gt; --configsection=&lt;section in configfile&gt;</b></dt> 
<dd>The jail to update</dd> 
<dt><b>-j &lt;jail&gt; --jail=&lt;jail&gt;</b></dt> 
<dd>The jail to update</dd> 
<dt><b>-d --dry-run</b></dt> 
<dd>Do a &quot;dry run&quot;. Show what will be done but don't do anything.</dd> 
<dt><b>-k --hardlink</b></dt> 
<dd>Try to create hardlinks instead of copying the files when updating</dd> 
<dt><b>-s &lt;file to skip&gt; --skip &lt;file to skip&gt;</b></dt> 
<dd>Do not update this file. The argument can either be the path in the jail or the path on the real system. In order to skip multiple files, use this option multiple times.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>jailkit(8)</b> <b>jk_check(8)</b> <b>jk_chrootlaunch(8)</b> <b>jk_chrootsh(8)</b> <b>jk_cp(8)</b> <b>jk_init(8)</b> <b>jk_jailuser(8)</b> <b>jk_list(8)</b> <b>jk_lsh(8)</b> <b>jk_procmailwrapper(8)</b> <b>jk_socketd(8)</b> <b>jk_uchroot(8)</b> <b><a href="/docs/linux/man/2-chroot/">chroot</a>(2)</b></p>
 <h2>COPYRIGHT</h2>
<p>Copyright (C) 2003, 2004, 2005, 2006, 2007, 2008, 2009, 2010 Olivier Sessink</p>
<p>Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p>
