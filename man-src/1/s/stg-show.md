---

title: "stg-show(1)"
name: "stg-show"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stg-show/"
description: "stg-show – Show patch commits"
---

<p>stg-show – Show patch commits</p> <h2>SYNOPSIS</h2>
<pre><code>stg show [OPTIONS] [patch-or-rev]... [-- &lt;path&gt;...]
stg show [OPTIONS] [--patch &lt;patch-or-rev&gt;]... [-- &lt;path&gt;...]
stg show [OPTIONS] [-A] [-U] [-H] [-- &lt;path&gt;...]</code></pre><h2>DESCRIPTION</h2>
<p>Show the commit log and diff corresponding to the given patches. The topmost patch is shown by default, or HEAD if no patches are applied. The output is similar to <b><a href="/docs/linux/man/1-git-show/">git-show</a></b>(1).</p> <h2>OPTIONS</h2>
<p>-p &lt;patch-or-rev&gt;, --patch=&lt;patch-or-rev&gt;</p>
<p>Patch or revision to show</p>
<p>-b &lt;branch&gt;, --branch=&lt;branch&gt;</p>
<p>Use &lt;branch&gt; instead of current branch</p>
<p>-s, --stat</p>
<p>Show a diffstat summary instead of the full diff</p>
<p>-O &lt;option&gt;, --diff-opt=&lt;option&gt;</p>
<p>Pass additional &lt;option&gt; to <b>git diff</b>.</p><p>See the <b><a href="/docs/linux/man/1-git-diff/">git-diff</a></b>(1) man page. This option may be specified multiple times.</p> <p>-A, --applied</p>
<p>Show the applied patches</p>
<p>-U, --unapplied</p>
<p>Show the unapplied patches</p>
<p>-H, --hidden</p>
<p>Show the hidden patches</p> <h2>STGIT</h2>
<p>Part of the StGit suite - see <b><a href="/docs/linux/man/1-stg/">stg</a></b>(1)</p>
