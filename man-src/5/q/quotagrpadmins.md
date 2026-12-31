---
title: "quotagrpadmins(5)"
name: "quotagrpadmins"
section: "5"
letter: "q"
url: "/docs/linux/man/5-quotagrpadmins/"
description: "quotagrpadmins – users responsible for group disk usage"
---

<p>quotagrpadmins – users responsible for group disk usage</p> <h2>SYNOPSIS</h2>
<pre><code>/etc/quotagrpadmins</code></pre><h2>DESCRIPTION</h2>
<p>The <b>quotagrpadmins</b> file lists administrators of user groups who will receive a warning if <b>warnquota --group</b> command finds a group exceeding its disk usage limits.</p>
<p>Each line consists of a group name followed by a colon and a user name. White space characters surrounding the names are allowed. Empty lines or lines starting with a hash sign or a semicolon are ignored.</p> <h2>EXAMPLE</h2>
<p># comment</p>
<p>users: root</p> <h2>FILES</h2>
<dl> 
<dt><b>/etc/quotagrpadmins</b></dt> 
<dd>list of group administrators</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-warnquota/">warnquota</a></b>(8).</p>
