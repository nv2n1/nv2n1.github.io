---

title: "osinfo-db-path(1)"
name: "osinfo-db-path"
section: "1"
letter: "o"
url: "/docs/linux/man/1-osinfo-db-path/"
description: "osinfo-db-path – Report database locations"
---

<p>osinfo-db-path – Report database locations</p> <h2>SYNOPSIS</h2>
<pre><code>osinfo-db-path [OPTIONS...]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>osinfo-db-path</b> tool will report the paths associated with the standard osinfo database locations:</p>
<dl> 
<dt><b>system</b></dt> 
<dd>This is the primary system-wide database location, intended for use by operating system vendors distributing database files in the native package format.</dd> 
<dt><b>local</b></dt> 
<dd>This is the secondary system-wide database location, intended for use by system administrators wishing to provide an updated database for all users.</dd> 
<dt><b>user</b></dt> 
<dd>This is the user private database location, intended for use by unprivileged local users wishing to provide applications they use with an updated database.</dd>
</dl>
<p>If run by a privileged account (ie root), the <b>local</b> database location will be reported by default, otherwise the <b>user</b> location will be reported.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--user</b></dt> 
<dd>Override the default behaviour to force reporting of the <b>user</b> database location.</dd> 
<dt><b>--local</b></dt> 
<dd>Override the default behaviour to force reporting of the <b>local</b> database location.</dd> 
<dt><b>--system</b></dt> 
<dd>Override the default behaviour to force reporting of the <b>system</b> database location.</dd> 
<dt><b>--dir=PATH</b></dt> 
<dd>Override the default behaviour to force reporting of the custom directory <b>PATH</b>.</dd> 
<dt><b>--root=PATH</b></dt> 
<dd>Prefix the database location with the root directory given by &quot;PATH&quot;. This is useful when wishing to report paths relative to a chroot environment or equivalent.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The exit status will be 0 if the requested path was reported, or 1 if the arguments were invalid.</p> <h2>SEE ALSO</h2>
<p>&quot;<a href="/docs/linux/man/1-osinfo-db-export/">osinfo-db-export</a>(1)&quot;, &quot;<a href="/docs/linux/man/1-osinfo-db-import/">osinfo-db-import</a>(1)&quot;</p> <h2>AUTHORS</h2>
<p>Daniel P. Berrange &lt;berrange@redhat.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2016 Red Hat, Inc.</p> <h2>LICENSE</h2>
<p>&quot;osinfo-db-import&quot; is distributed under the terms of the GNU LGPL v2+ license. This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE</p>
