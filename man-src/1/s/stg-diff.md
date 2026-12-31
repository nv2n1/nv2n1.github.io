---

title: "stg-diff(1)"
name: "stg-diff"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stg-diff/"
description: "stg-diff – Show a diff"
---

<p>stg-diff – Show a diff</p> <h2>SYNOPSIS</h2>
<pre><code>stg diff [OPTIONS] [path]...</code></pre><h2>DESCRIPTION</h2>
<p>Show the diff (default) or diffstat between the current working copy or a tree-ish object and another tree-ish object (defaulting to HEAD). File names can also be given to restrict the diff output. The tree-ish object has the format accepted by the <b><a href="/docs/linux/man/1-stg-id/">stg-id</a></b>(1) command.</p> <h2>OPTIONS</h2>
<p>-r &lt;revspec&gt;, --range=&lt;revspec&gt;</p>
<p>Show diff between specified revisions. Revisions ranges are specified as <i>rev1[..[rev2]]</i>. The revisions may be standard Git revision specifiers or patches.</p>
<p>-s, --stat</p>
<p>Show the stat instead of the diff</p>
<p>-O &lt;option&gt;, --diff-opt=&lt;option&gt;</p>
<p>Pass additional &lt;option&gt; to <b>git diff</b>.</p><p>See the <b><a href="/docs/linux/man/1-git-diff/">git-diff</a></b>(1) man page. This option may be specified multiple times.</p> <h2>STGIT</h2>
<p>Part of the StGit suite - see <b><a href="/docs/linux/man/1-stg/">stg</a></b>(1)</p>
