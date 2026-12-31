---

title: "stg-log(1)"
name: "stg-log"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stg-log/"
description: "stg-log – Display or optionally clear the stack changelog"
---

<p>stg-log – Display or optionally clear the stack changelog</p> <h2>SYNOPSIS</h2>
<pre><code>stg log [OPTIONS] [--] [patch]...
stg log --clear</code></pre><h2>DESCRIPTION</h2>
<p>Show the history of changes to the stack. If one or more patch names are given, only the changes affecting those patches are shown.</p>
<p>The <b><a href="/docs/linux/man/1-stg-undo/">stg-undo</a></b>(1) and <b><a href="/docs/linux/man/1-stg-redo/">stg-redo</a></b>(1) commands may be used to step back and forth through historical stack states. The <b><a href="/docs/linux/man/1-stg-reset/">stg-reset</a></b>(1) command may be used to reset the stack directly to a historic state.</p>
<p>The <i>--clear</i> option may be used to delete the stack’s change history. Undo and redo are unavailable on a stack without change history. Clearing the stack state history cannot be undone.</p> <h2>OPTIONS</h2>
<p>-b &lt;branch&gt;, --branch=&lt;branch&gt;</p>
<p>Use &lt;branch&gt; instead of current branch</p>
<p>-d, --diff</p>
<p>Show stack state diffs</p>
<p>-n &lt;n&gt;, --number=&lt;n&gt;</p>
<p>Limit output to &lt;n&gt; commits</p>
<p>-f, --full</p>
<p>Show using full commit log format</p>
<p>-g, --graphical</p>
<p>Run gitk instead of printing to stdout</p>
<p>--clear</p>
<p>Clear the stack history</p> <h2>STGIT</h2>
<p>Part of the StGit suite - see <b><a href="/docs/linux/man/1-stg/">stg</a></b>(1)</p>
