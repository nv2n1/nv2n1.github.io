---
title: "manifake(1)"
name: "manifake"
section: "1"
letter: "m"
url: "/docs/linux/man/1-manifake/"
description: "manifake – creates a MANIFEST.new out of a MANIFEST file"
---

<p>manifake – creates a MANIFEST.new out of a MANIFEST file</p> <h2>SYNOPSIS</h2>
<pre><code>manifake</code></pre><h2>DESCRIPTION</h2>
<p><i>Manifake</i> is a real simpleminded program that takes a MANIFEST file, such as one produced by a shar program, and creates a MANIFEST.new file ready to be used by all the dist programs. What it does is that all archive numbers are removed and the optional leading comments up to a dashed-line are thrown away.</p>
<p><i>Manifake</i> will typically be used when converting an existing package to use <i>metaconfig</i> or any other dist utility.</p> <h2>AUTHOR</h2>
<p>Raphael Manfredi &lt;Raphael.Manfredi@pobox.com&gt;</p> <h2>FILES</h2>
<dl> 
<dt>MANIFEST</dt> 
<dd>Original manifest produced by some shar program</dd> 
<dt>MANIFEST.new</dt> 
<dd>Faked manifest file, suitable for use by any dist programs.</dd>
</dl> <h2>SEE ALSO</h2>
<p>makedist(1), metaconfig(1), pat(1).</p>
