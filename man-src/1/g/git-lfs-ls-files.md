---
title: "git-lfs-ls-files(1)"
name: "git-lfs-ls-files"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-lfs-ls-files/"
description: "git-lfs-ls-files – Show information about Git LFS files in the index and working tree"
---

<p>git-lfs-ls-files – Show information about Git LFS files in the index and working tree</p> <h2>SYNOPSIS</h2>
<pre><code>git lfs ls-files [&lt;ref&gt;]
git lfs ls-files &lt;ref&gt; &lt;ref&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Display paths of Git LFS files that are found in the tree at the given reference. If no reference is given, scan the currently checked-out branch. If two references are given, the LFS files that are modified between the two references are shown; deletions are not listed.</p>
<p>An asterisk (*) after the OID indicates a full object, a minus (-) indicates an LFS pointer.</p> <h2>OPTIONS</h2>
<p>-l, --long</p>
<p>Show the entire 64 character OID, instead of just first 10.</p>
<p>-s, --size</p>
<p>Show the size of the LFS object between parenthesis at the end of a line.</p>
<p>-d, --debug</p>
<p>Show as much information as possible about a LFS file. This is intended for manual inspection; the exact format may change at any time.</p>
<p>-a, --all</p>
<p>Inspects the full history of the repository, not the current HEAD (or other provided reference). This will include previous versions of LFS objects that are no longer found in the current tree.</p>
<p>--deleted</p>
<p>Shows the full history of the given reference, including objects that have been deleted.</p>
<p>-I &lt;paths&gt;, --include=&lt;paths&gt;</p>
<p>Include paths matching only these patterns; see [_fetch_settings].</p>
<p>-X &lt;paths&gt;, --exclude=&lt;paths&gt;</p>
<p>Exclude paths matching any of these patterns; see [_fetch_settings].</p>
<p>-n, --name-only</p>
<p>Show only the lfs tracked file names.</p>
<p>-j, --json</p>
<p>Writes Git LFS file information as JSON to STDOUT, if the command exits successfully. Intended for interoperation with external tools. If --debug is also provided, that option takes precedence. If any of --long, --size, or --name-only are provided, those options will have no effect.</p> <h2>SEE ALSO</h2>
<p>git-lfs-status(1), git-lfs-config(5).</p>
<p>Part of the git-lfs(1) suite.</p>
