---

title: "git-prune-packed(1)"
name: "git-prune-packed"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-prune-packed/"
description: "git-prune-packed – Remove extra objects that are already in pack files"
---

<p>git-prune-packed – Remove extra objects that are already in pack files</p> <h2>SYNOPSIS</h2>
<pre><code>git prune-packed [-n | --dry-run] [-q | --quiet]</code></pre><h2>DESCRIPTION</h2>
<p>This program searches the <b>$GIT_OBJECT_DIRECTORY</b> for all objects that currently exist in a pack file as well as in the independent object directories.</p>
<p>All such extra objects are removed.</p>
<p>A pack is a collection of objects, individually compressed, with delta compression applied, stored in a single file, with an associated index file.</p>
<p>Packs are used to reduce the load on mirror systems, backup engines, disk storage, etc.</p> <h2>OPTIONS</h2>
<p>-n, --dry-run</p>
<p>Don’t actually remove any objects, only show those that would have been removed.</p>
<p>-q, --quiet</p>
<p>Squelch the progress indicator.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-git-pack-objects/">git-pack-objects</a></b>(1) <b><a href="/docs/linux/man/1-git-repack/">git-repack</a></b>(1)</p> <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p>
