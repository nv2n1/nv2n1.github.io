---
title: "borg-rename(1)"
name: "borg-rename"
section: "1"
letter: "b"
url: "/docs/linux/man/1-borg-rename/"
description: "borg-rename – Rename an existing archive"
---

<p>borg-rename - Rename an existing archive</p> <h2>SYNOPSIS</h2>
<pre><code>borg [common options] rename [options] ARCHIVE NEWNAME</code></pre><h2>DESCRIPTION</h2>
<p>This command renames an archive in the repository.</p>
<p>This results in a different archive ID.</p> <h2>OPTIONS</h2>
<p>See <i>borg-common(1)</i> for common options of Borg commands.</p> <h3>arguments</h3> <dl> 
<dt><b>ARCHIVE</b></dt> 
<dd>archive to rename</dd> 
<dt><b>NEWNAME</b></dt> 
<dd>the new archive name to use</dd>
</dl><h2>EXAMPLES</h2> 
<pre>$ borg create /path/to/repo::archivename ~
$ borg list /path/to/repo
archivename                          Mon, 2016-02-15 19:50:19
$ borg rename /path/to/repo::archivename newname
$ borg list /path/to/repo
newname                              Mon, 2016-02-15 19:50:19
</pre>
<h2>SEE ALSO</h2>
<p><i>borg-common(1)</i></p> <h2>Author</h2>
<p>The Borg Collective</p>
