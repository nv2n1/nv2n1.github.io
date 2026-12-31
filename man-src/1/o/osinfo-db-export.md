---

title: "osinfo-db-export(1)"
name: "osinfo-db-export"
section: "1"
letter: "o"
url: "/docs/linux/man/1-osinfo-db-export/"
description: "osinfo-db-export – Export to a osinfo database archive"
---

<p>osinfo-db-export – Export to a osinfo database archive</p> <h2>SYNOPSIS</h2>
<pre><code>osinfo-db-export [OPTIONS...] [ARCHIVE-FILE]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>osinfo-db-export</b> tool will create an osinfo database archive file containing the content from one of the standard local database locations:</p>
<dl> 
<dt><b>system</b></dt> 
<dd>This is the primary system-wide database location, intended for use by operating system vendors distributing database files in the native package format.</dd> 
<dt><b>local</b></dt> 
<dd>This is the secondary system-wide database location, intended for use by system administrators wishing to provide an updated database for all users.</dd> 
<dt><b>user</b></dt> 
<dd>This is the user private database location, intended for use by unprivileged local users wishing to provide applications they use with an updated database.</dd>
</dl>
<p>If run by a privileged account (ie root), the <b>local</b> database location will be used by default, otherwise the <b>user</b> location will be used.</p>
<p>If no <b>ARCHIVE-FILE</b> path is given, an automatically generated filename will be used, taking the format <b>osinfo-db-$VERSION.tar.xz</b>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--user</b></dt> 
<dd>Override the default behaviour to force archiving files from the <b>user</b> database location.</dd> 
<dt><b>--local</b></dt> 
<dd>Override the default behaviour to force archiving files from the <b>local</b> database location.</dd> 
<dt><b>--system</b></dt> 
<dd>Override the default behaviour to force archiving files from the <b>system</b> database location.</dd> 
<dt><b>--dir=PATH</b></dt> 
<dd>Override the default behaviour to force archiving files from the custom directory <b>PATH</b>.</dd> 
<dt><b>--root=PATH</b></dt> 
<dd>Prefix the database location with the root directory given by &quot;PATH&quot;. This is useful when wishing to archive files that are in a chroot environment or equivalent.</dd> 
<dt><b>--version=VERSION</b></dt> 
<dd>Set the version string for the files in the archive to <b>VERSION</b>. If this argument is not given, the version will be set to the current date in the format <b>YYYYMMDD</b>.</dd> 
<dt><b>--license=LICENSE-FILE</b></dt> 
<dd>Add &quot;LICENSE-FILE&quot; to the generated archive as an entry named &quot;LICENSE&quot;.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Display verbose progress information when archiving files</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The exit status will be 0 if all files were packed successfully, or 1 if at least one file could not be packed into the archive.</p> <h2>SEE ALSO</h2>
<p>&quot;<a href="/docs/linux/man/1-osinfo-db-import/">osinfo-db-import</a>(1)&quot;, &quot;<a href="/docs/linux/man/1-osinfo-db-path/">osinfo-db-path</a>(1)&quot;</p> <h2>AUTHORS</h2>
<p>Daniel P. Berrange &lt;berrange@redhat.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2016 Red Hat, Inc.</p> <h2>LICENSE</h2>
<p>&quot;osinfo-db-export&quot; is distributed under the terms of the GNU LGPL v2+ license. This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE</p>
