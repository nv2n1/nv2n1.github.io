---
title: "sestatus(8)"
name: "sestatus"
section: "8"
letter: "s"
url: "/docs/linux/man/8-sestatus/"
description: "sestatus – SELinux status tool"
---

<p>sestatus – SELinux status tool</p>
 <h2>SYNOPSIS</h2>
<p>sestatus [-v] [-b]</p><p>This tool is used to get the status of a system running SELinux.</p><h2>DESCRIPTION</h2>
<p>This manual page describes the <b>sestatus</b> program.</p>
<p>This tool is used to get the status of a system running SELinux. It displays data about whether SELinux is enabled or disabled, location of key directories, and the loaded policy with its status as shown in the example:</p>
<p>&gt; sestatus
<br/>
SELinux status: enabled
<br/>
SELinuxfs mount: /selinux
<br/>
SELinux root directory: /etc/selinux
<br/>
Loaded policy name: targeted
<br/>
Current mode: permissive
<br/>
Mode from config file: enforcing
<br/>
Policy MLS status: enabled
<br/>
Policy deny_unknown status: allow
<br/>
Memory protection checking: actual (secure)
<br/>
Max kernel policy version: 26</p>
<p><b>sestatus</b> can also be used to display:</p> <dl> 
<dt>-</dt> 
<dd>The security context of files and processes listed in the <i>/etc/sestatus.conf</i> file. The format of this file is described in <b><a href="/docs/linux/man/5-sestatus-conf/">sestatus.conf</a></b>(5).</dd> 
<dt>-</dt> 
<dd>The status of booleans.</dd>
</dl>  <h2>OPTIONS</h2>
<p><b>-v</b></p>
<p>Displays the contexts of files and processes listed in the <i>/etc/sestatus.conf</i> file. It also checks whether the file is a symbolic link, if so then the context of the target file is also shown.</p><p>The following contexts will always be displayed:</p>
<p>The current process context
<br/>
The init process context
<br/>
The controlling terminal file context</p> <p><b>-b</b></p>
<p>Display the current state of booleans.</p>
 <h2>FILES</h2>
<p><i>/etc/sestatus.conf</i></p>
 <h2>AUTHOR</h2>
<p>This man page was written by Daniel Walsh &lt;dwalsh@redhat.com&gt;. <br/> The program was written by Chris PeBenito &lt;pebenito@gentoo.org&gt;</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-selinux/">selinux</a></b>(8), <b><a href="/docs/linux/man/5-sestatus-conf/">sestatus.conf</a></b>(5)</p>
