---
title: "borg2-repo-delete(1)"
name: "borg2-repo-delete"
section: "1"
letter: "b"
url: "/docs/linux/man/1-borg2-repo-delete/"
description: "borg-repo-delete – Deletes a repository."
---

<p>borg-repo-delete - Deletes a repository.</p> <h2>SYNOPSIS</h2>
<pre><code>borg [common options] repo-delete [options]</code></pre><h2>DESCRIPTION</h2>
<p>This command deletes a complete repository.</p>
<p>When you delete a complete repository, the security info and local cache for it (if any) are also deleted. Alternatively, you can delete just the local cache with the <b>--cache-only</b> option, or keep the security info with the <b>--keep-security-info</b> option.</p>
<p><b>--force</b> also destroys a store that has no repository config, provided it looks like a borg store (it has the packs, archives, index and config namespaces).</p>
<p>Deleting a repository needs its key, as locking it needs the key. If the key is lost, the repository is useless and has to be deleted with the storage's own tools.</p>
<p>Always first use <b>--dry-run --list</b> to see what would be deleted.</p> <h2>OPTIONS</h2>
<p>See <i><a href="/docs/linux/man/1-borg-common/">borg-common</a>(1)</i> for common options of Borg commands.</p> <h3>options</h3> <dl> 
<dt><b>-n<i>,</i><b> --dry-run</b></b></dt> 
<dd>do not change the repository</dd> 
<dt><b>--list</b></dt> 
<dd>output a verbose list of archives</dd> 
<dt><b>--force</b></dt> 
<dd>do not ask for confirmation, just delete the repository. this also works if the repository is damaged to a point where its archives can not be listed anymore.</dd> 
<dt><b>--cache-only</b></dt> 
<dd>delete only the local cache for the given repository</dd> 
<dt><b>--keep-security-info</b></dt> 
<dd>keep the local security info when deleting a repository</dd>
</dl><h2>EXAMPLES</h2> 
<pre># delete the whole repository and the related local cache:
$ borg repo-delete
You requested to DELETE the following repository completely *including* 2 archives it contains:
------------------------------------------------------------------------------
Repository ID: e7046adda9b2a76bb4fac8d707ab7dc12a836391c8c3612cc12d461e713c5bc1
Location: /path/to/repo
------------------------------------------------------------------------------
Type 'YES' if you understand this and want to continue: YES
</pre>
<h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-borg-common/">borg-common</a>(1)</i></p> <h2>Author</h2>
<p>The Borg Collective</p>
