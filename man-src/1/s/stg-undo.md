---

title: "stg-undo(1)"
name: "stg-undo"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stg-undo/"
description: "stg-undo – Undo the last command"
---

<p>stg-undo – Undo the last command</p> <h2>SYNOPSIS</h2>
<pre><code>stg undo [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>Reset the patch stack to the state before the last operation. Consecutive undos will go back to yet older stack states.</p> <h2>OPTIONS</h2>
<p>-n &lt;n&gt;, --number=&lt;n&gt;</p>
<p>Undo the last &lt;n&gt; commands</p>
<p>--hard</p>
<p>Discard changes in the index and worktree</p> <h2>STGIT</h2>
<p>Part of the StGit suite - see <b><a href="/docs/linux/man/1-stg/">stg</a></b>(1)</p>
