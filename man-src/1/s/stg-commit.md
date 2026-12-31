---

title: "stg-commit(1)"
name: "stg-commit"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stg-commit/"
description: "stg-commit – Finalize patches to the stack base"
---

<p>stg-commit – Finalize patches to the stack base</p> <h2>SYNOPSIS</h2>
<pre><code>stg commit [OPTIONS] [patch]...
stg commit [OPTIONS] -n &lt;number&gt;
stg commit [OPTIONS] --all</code></pre><h2>DESCRIPTION</h2>
<p>Finalize one or more patches into the base of the current stack and remove them from the series. This is the opposite of <b><a href="/docs/linux/man/1-stg-uncommit/">stg-uncommit</a></b>(1). Use this command when a patch is completed and no longer needs to be managed with StGit.</p>
<p>By default, the bottommost patch is committed. If patch names are given, the stack is rearranged so that those patches are at the bottom, and then they are committed.</p>
<p>The -n/--number option specifies the number of applied patches to commit (counting from the bottom of the stack). If -a/--all is given, all applied patches are committed.</p> <h2>OPTIONS</h2>
<p>-n &lt;number&gt;, --number=&lt;number&gt;</p>
<p>Commit the specified number of applied patches</p>
<p>-a, --all</p>
<p>Commit all applied patches</p>
<p>--allow-empty</p>
<p>Allow empty patches to be committed</p> <h2>STGIT</h2>
<p>Part of the StGit suite - see <b><a href="/docs/linux/man/1-stg/">stg</a></b>(1)</p>
