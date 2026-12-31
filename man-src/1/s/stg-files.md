---

title: "stg-files(1)"
name: "stg-files"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stg-files/"
description: "stg-files – Show files modified by a patch"
---

<p>stg-files – Show files modified by a patch</p> <h2>SYNOPSIS</h2>
<pre><code>stg files [OPTIONS] [revision]</code></pre><h2>DESCRIPTION</h2>
<p>Show the files modified by a patch. The files of the topmost patch are shown by default. Passing the <i>--stat</i> option shows the diff statistics for the given patch. Note that this command does not show the files modified in the working tree and not yet included in the patch by a <i>refresh</i> command. Use the <i>diff</i> or <i>status</i> commands to show these files.</p> <h2>OPTIONS</h2>
<p>-s, --stat</p>
<p>Show patch’s diffstat</p>
<p>--bare</p>
<p>Print bare file names. This is useful for scripting.</p> <h2>STGIT</h2>
<p>Part of the StGit suite - see <b><a href="/docs/linux/man/1-stg/">stg</a></b>(1)</p>
