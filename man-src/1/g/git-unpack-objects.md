---

title: "git-unpack-objects(1)"
name: "git-unpack-objects"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-unpack-objects/"
description: "git-unpack-objects – Unpack objects from a packed archive"
---

<p>git-unpack-objects – Unpack objects from a packed archive</p> <h2>SYNOPSIS</h2>
<pre><code>git unpack-objects [-n] [-q] [-r] [--strict]</code></pre><h2>DESCRIPTION</h2>
<p>Read a packed archive (.pack) from the standard input, expanding the objects contained within and writing them into the repository in &quot;loose&quot; (one object per file) format.</p>
<p>Objects that already exist in the repository will <b>not</b> be unpacked from the packfile. Therefore, nothing will be unpacked if you use this command on a packfile that exists within the target repository.</p>
<p>See <b><a href="/docs/linux/man/1-git-repack/">git-repack</a></b>(1) for options to generate new packs and replace existing ones.</p> <h2>OPTIONS</h2>
<p>-n</p>
<p>Dry run. Check the pack file without actually unpacking the objects.</p>
<p>-q</p>
<p>The command usually shows percentage progress. This flag suppresses it.</p>
<p>-r</p>
<p>When unpacking a corrupt packfile, the command dies at the first corruption. This flag tells it to keep going and make the best effort to recover as many objects as possible.</p>
<p>--strict</p>
<p>Don’t write objects with broken content or links.</p>
<p>--max-input-size=&lt;size&gt;</p>
<p>Die, if the pack is larger than &lt;size&gt;.</p> <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p>
