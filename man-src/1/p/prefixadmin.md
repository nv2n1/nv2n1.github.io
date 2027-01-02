---
title: "prefixadmin(1)"
name: "prefixadmin"
section: "1"
letter: "p"
url: "/docs/linux/man/1-prefixadmin/"
description: "prefixadmin – administer prefix's to work with App::Options"
---

<p>prefixadmin – administer prefix's to work with App::Options</p> <h2>SYNOPSIS</h2>
<pre><code>prefixadmin [OPTION]</code></pre><h2>DESCRIPTION</h2>
<p>The prefixadmin have the following options: <br/>
</p>
<dl> 
<dt><b>--prefix</b>=<i>PATH</i></dt> 
<dd>the directory path to be administered (generally an 'application root' directory)</dd> 
<dt><b>--remote</b></dt> 
<dd>run the command remotely using 'ssh' rather than locally as the logged in user</dd> 
<dt><b>--remote_host</b>=[<i>REMOTE HOSTS</i>]</dt> 
<dd>(for --remote option) wich server(s) to run the prefixadmin on. Comma delimited list. (optionally user@host:/pr/ef/ix)</dd> 
<dt><b>--remote_prefix</b>=<i>PATH</i></dt> 
<dd>directory on remote machine to administer</dd> 
<dt><b>--remote_user</b>=<i>USER</i></dt> 
<dd>the username to run the remote command</dd> 
<dt><b>--op</b>=[<i>OPERATIONS</i>]</dt> 
<dd>list of operations to perform [fix] (check,fix)</dd> 
<dt><b>--username=</b><i>USER</i></dt> 
<dd>the user name that a prefix should be shared as</dd> 
<dt><b>--group</b>=<i>GROUP</i></dt> 
<dd>the group name that a prefix should be shared as</dd> 
<dt><b>--verbose</b>=<i>LEVEL</i></dt> 
<dd>level of detail to print</dd>
</dl>
<p>This manual page was written for the Debian distribution because the original program does not have a manual page.</p> <h2>AUTHOR</h2>
<p>Prefixadmin was written by Stephen Adkins &lt;spadkins@gmail.com&gt;, and is part of the App-Options distribution.</p>
<p>This manual page was written by Jotam Jr. Trejo &lt;jotamjr@debian.org.sv&gt;, for the Debian systems (but may be used by others).</p>
