---
title: "pip3-hash(1)"
name: "pip3-hash"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pip3-hash/"
description: "pip3-hash – description of pip3 hash command"
---

<p>pip3-hash – description of pip3 hash command</p> <h2>DESCRIPTION</h2>
<p>Compute a hash of a local package archive.</p>
<p>These can be used with --hash in a requirements file to do repeatable installs.</p>
 <h2>USAGE</h2> 
<pre>python -m pip hash [options] &lt;file&gt; ...
</pre>
<h2>OPTIONS</h2> <dl> 
<dt><b>-a, --algorithm &lt;algorithm&gt;</b></dt> 
<dd>The hash algorithm to use: one of sha256, sha384, sha512 <p>(environment variable: <b>PIP_ALGORITHM</b>)</p> </dd>
</dl> <h2>Author</h2>
<p>pip developers</p> <h2>Copyright</h2>
<p>The pip developers</p>
