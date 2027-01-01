---
title: "stg-spill(1)"
name: "stg-spill"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stg-spill/"
description: "stg-spill – Spill changes from the topmost patch"
---

<p>stg-spill – Spill changes from the topmost patch</p> <h2>SYNOPSIS</h2>
<pre><code>stg spill [OPTIONS] [path]...</code></pre><h2>DESCRIPTION</h2>
<p>Spill changes from the topmost patch. Changes are removed from the patch, but remain in the index and worktree.</p>
<p>Spilling a patch may be useful for reselecting the files/hunks to be included in the patch.</p> <h2>OPTIONS</h2>
<p>-a &lt;note&gt;, --annotate=&lt;note&gt;</p>
<p>Annotate the patch log entry with note</p>
<p>-r, --reset</p>
<p>Also reset the index such that the patch’s changes only remain in the worktree. Without this option, the patch’s changes will be in both the index and worktree.</p>
<p>--committer-date-is-author-date</p>
<p>Instead of using the current time as the committer date, use the author date of the commit as the committer date.</p> <h2>STGIT</h2>
<p>Part of the StGit suite - see <b><a href="/docs/linux/man/1-stg/">stg</a></b>(1)</p>
