---

title: "stg-id(1)"
name: "stg-id"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stg-id/"
description: "stg-id – Print git hash of a StGit revision"
---

<p>stg-id – Print git hash of a StGit revision</p> <h2>SYNOPSIS</h2>
<pre><code>stg id [OPTIONS] [revision]</code></pre><h2>DESCRIPTION</h2>
<p>Print the hash (object id) of a StGit revision.</p>
<p>In addition to standard Git revision specifiers (revspecs), patches may be of a stack. If no branch is specified, the current branch is used by default. The parent of a patch may be specified with <i>[&lt;branch&gt;:]&lt;patch&gt;^</i>.</p> <h2>OPTIONS</h2>
<p>-b &lt;branch&gt;, --branch=&lt;branch&gt;</p>
<p>Use &lt;branch&gt; instead of current branch</p> <h2>STGIT</h2>
<p>Part of the StGit suite - see <b><a href="/docs/linux/man/1-stg/">stg</a></b>(1)</p>
