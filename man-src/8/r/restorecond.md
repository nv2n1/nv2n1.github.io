---
title: "restorecond(8)"
name: "restorecond"
section: "8"
letter: "r"
url: "/docs/linux/man/8-restorecond/"
description: "restorecond – daemon that watches for file creation and then sets the default SELinux file context"
---

<p>restorecond – daemon that watches for file creation and then sets the default SELinux file context</p>
 <h2>SYNOPSIS</h2>
<pre><code>restorecond [-d] [-h] [-f restorecond_file ] [-F] [-u] [-v]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page describes the <b>restorecond</b> program.</p>
<p>This daemon uses inotify to watch files listed in the /etc/selinux/restorecond.conf, when they are created, this daemon will make sure they have the correct file context associated with the policy.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b></dt> 
<dd>Turns on debugging mode. Application will stay in the foreground and lots of debugs messages start printing.</dd> 
<dt><b>-h</b></dt> 
<dd>Print usage statement.</dd> 
<dt><b>-f restorecond_file</b></dt> 
<dd>Use alternative restorecond.conf file.</dd> 
<dt><b>-F</b></dt> 
<dd>Run in foreground, do not become a daemon.</dd> 
<dt><b>-u</b></dt> 
<dd>Turns on user mode. Runs restorecond in the user session and reads /etc/selinux/restorecond_user.conf. Uses dbus to make sure only one restorecond is running per user session.</dd> 
<dt><b>-v</b></dt> 
<dd>Turns on verbose debugging. (Report missing files)  </dd>
</dl> <h2>AUTHOR</h2>
<p>This man page and program was written by Dan Walsh &lt;dwalsh@redhat.com&gt;.</p>
 <h2>FILES</h2>
<p>/etc/selinux/restorecond.conf /etc/selinux/restorecond_user.conf</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-restorecon/">restorecon</a></b>(8),</p>
