---

title: "stg-redo(1)"
name: "stg-redo"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stg-redo/"
description: "stg-redo – Undo the last undo operation"
---

<p>stg-redo – Undo the last undo operation</p> <h2>SYNOPSIS</h2>
<pre><code>stg redo [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>If the last command was an undo, the patch stack state will be reset to its state before the undo. Consecutive redos will undo the effects of consecutive invocations of <b><a href="/docs/linux/man/1-stg-undo/">stg-undo</a></b>(1).</p>
<p>It is an error to redo if the last stack-modifying command was not an undo.</p> <h2>OPTIONS</h2>
<p>-n &lt;n&gt;, --number=&lt;n&gt;</p>
<p>Undo the last &lt;n&gt; undos</p>
<p>--hard</p>
<p>Discard changes in the index and worktree</p> <h2>STGIT</h2>
<p>Part of the StGit suite - see <b><a href="/docs/linux/man/1-stg/">stg</a></b>(1)</p>
