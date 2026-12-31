---

title: "stg-pop(1)"
name: "stg-pop"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stg-pop/"
description: "stg-pop – Pop (unapply) one or more applied patches"
---

<p>stg-pop – Pop (unapply) one or more applied patches</p> <h2>SYNOPSIS</h2>
<pre><code>stg pop [OPTIONS] [patch]...
stg pop [OPTIONS] --all
stg pop [OPTIONS] -n &lt;number&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Pop (unapply) one or more applied patches.</p>
<p>By default, the topmost applied patch is popped.</p>
<p>If ranges of patches are specified, pop and push operations are performed such that only the patches specified on the command line are unapplied at the end of the operation. It is possible for some of these intermediate push operations to fail due to conflicts if patches are popped out of last-pushed first-popped order.</p> <h2>OPTIONS</h2>
<p>-a, --all</p>
<p>Pop all applied patches</p>
<p>-n &lt;number&gt;, --number=&lt;number&gt;</p>
<p>Pop the specified &lt;number&gt; of patches.</p><p>A negative number indicates to pop all but that number of patches</p> <p>-s, --spill</p>
<p>Keep patches' modifications in index and worktree after popping</p>
<p>-k, --keep</p>
<p>Keep the local changes</p> <h2>STGIT</h2>
<p>Part of the StGit suite - see <b><a href="/docs/linux/man/1-stg/">stg</a></b>(1)</p>
