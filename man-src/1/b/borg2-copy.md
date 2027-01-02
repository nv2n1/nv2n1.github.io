---
title: "borg2-copy(1)"
name: "borg2-copy"
section: "1"
letter: "b"
url: "/docs/linux/man/1-borg2-copy/"
description: "borg-copy – Copy an archive to a new archive name."
---

<p>borg-copy - Copy an archive to a new archive name.</p> <h2>SYNOPSIS</h2>
<pre><code>borg [common options] copy [options] OLDNAME NEWNAME</code></pre><h2>DESCRIPTION</h2>
<p>This command copies an existing archive to a new archive with a different name, keeping the existing archive.</p>
<p>Afterwards, the repository has two archives with the same contents, but with different names and different archive IDs. The copy is an independent archive: deleting either of the two archives keeps the other one intact, because <b>borg compact</b> only frees chunks that no remaining archive references.</p>
<p>Copying is cheap and fast: no file content is read or written, only a new archive metadata object is created. Like any deduplicated archives, the two archives share their data, so a copy needs almost no additional repository space.</p>
<p>Because archive names do not need to be unique, NEWNAME may also be the name of some <i>other</i> already existing archive - the copy then just becomes another archive of that archive series.</p>
<p>NEWNAME must be different from the name of the archive that is copied, though: the copy would get identical metadata and thus the same archive ID as its source, so no second archive could be created.</p>
<p>OLDNAME must match precisely one archive: give an archive name (if it is unique) or an archive ID, like <b>aid:d34db33f</b>.</p>
<p>Note: to copy archives into a <i>different</i> repository, use <b>borg transfer</b>.</p> <h2>OPTIONS</h2>
<p>See <i><a href="/docs/linux/man/1-borg-common/">borg-common</a>(1)</i> for common options of Borg commands.</p> <h3>arguments</h3> <dl> 
<dt><b>OLDNAME</b></dt> 
<dd>specify the existing archive name or ID</dd> 
<dt><b>NEWNAME</b></dt> 
<dd>specify the new archive name</dd>
</dl><h2>EXAMPLES</h2> 
<pre># create an archive, then keep a copy of it under a stable name:
$ borg create backup-2016-02-15 ~
$ borg copy backup-2016-02-15 known-good
$ borg repo-list
d7b79fd3  Sat, 2026-08-29 14:39:27 +0200  backup-2016-02-15              tw          MacBook-Pro
f81040e3  Sat, 2026-08-29 14:39:27 +0200  known-good                   tw          MacBook-Pro
# the copy is an independent archive:
# after deleting (and compacting away) the original, the copy is still complete.
$ borg delete backup-2016-02-15
$ borg compact
$ borg extract known-good
# if the archive name is not unique, address the archive by its ID:
$ borg copy aid:d7b79fd3 known-good
</pre>
<h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-borg-common/">borg-common</a>(1)</i></p> <h2>Author</h2>
<p>The Borg Collective</p>
