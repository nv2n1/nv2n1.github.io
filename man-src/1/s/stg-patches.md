---

title: "stg-patches(1)"
name: "stg-patches"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stg-patches/"
description: "stg-patches – Show patches that modify files"
---

<p>stg-patches – Show patches that modify files</p> <h2>SYNOPSIS</h2>
<pre><code>stg patches [OPTIONS] [path]...</code></pre><h2>DESCRIPTION</h2>
<p>Show the applied patches modifying the given paths. Without path arguments, the files modified in the working tree are used as the paths.</p> <h2>OPTIONS</h2>
<p>-b &lt;branch&gt;, --branch=&lt;branch&gt;</p>
<p>Use &lt;branch&gt; instead of current branch</p>
<p>-d, --diff</p>
<p>Show the diff for the given paths</p>
<p>-O &lt;option&gt;, --diff-opt=&lt;option&gt;</p>
<p>Pass additional &lt;option&gt; to <b>git diff</b>.</p><p>See the <b><a href="/docs/linux/man/1-git-diff/">git-diff</a></b>(1) man page. This option may be specified multiple times.</p> <h2>STGIT</h2>
<p>Part of the StGit suite - see <b><a href="/docs/linux/man/1-stg/">stg</a></b>(1)</p>
