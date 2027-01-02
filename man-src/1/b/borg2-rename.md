---
title: "borg2-rename(1)"
name: "borg2-rename"
section: "1"
letter: "b"
url: "/docs/linux/man/1-borg2-rename/"
description: "borg-rename – Rename an existing archive."
---

<p>borg-rename - Rename an existing archive.</p> <h2>SYNOPSIS</h2>
<pre><code>borg [common options] rename [options] OLDNAME NEWNAME</code></pre><h2>DESCRIPTION</h2>
<p>This command renames an archive in the repository.</p>
<p>This results in a different archive ID.</p> <h2>OPTIONS</h2>
<p>See <i><a href="/docs/linux/man/1-borg-common/">borg-common</a>(1)</i> for common options of Borg commands.</p> <h3>arguments</h3> <dl> 
<dt><b>OLDNAME</b></dt> 
<dd>specify the current archive name</dd> 
<dt><b>NEWNAME</b></dt> 
<dd>specify the new archive name</dd>
</dl><h2>EXAMPLES</h2> 
<pre>$ borg create archivename ~
$ borg repo-list
516c2a16  Sat, 2026-08-29 14:39:58 +0200  archivename                  tw          MacBook-Pro
# renaming rewrites the archive metadata, so the archive ID changes:
$ borg rename archivename newname
$ borg repo-list
3aaef11e  Sat, 2026-08-29 14:39:58 +0200  newname                      tw          MacBook-Pro
</pre>
<h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-borg-common/">borg-common</a>(1)</i></p> <h2>Author</h2>
<p>The Borg Collective</p>
