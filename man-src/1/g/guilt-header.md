---

title: "guilt-header(1)"
name: "guilt-header"
section: "1"
letter: "g"
url: "/docs/linux/man/1-guilt-header/"
description: "guilt-header – Print a patch header"
---

<p>guilt-header – Print a patch header</p> <h2>SYNOPSIS</h2>
<pre><code>guilt header [-eE] [&lt;patchname&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>Prints either the topmost patch’s header or the header of a specified patch.</p>

<p>-e</p>
<p>Open the header in an editor, instead of printing it.</p>
<p>-E</p>
<p>Open the raw patch in an editor, instead of printing it.</p>
<p>&lt;patchname&gt;</p>
<p>Name of the patch. If a patch with exactly this name exists, use it. Otherwise, treat the name as a regexp; if the regexp matches a single patch, use it. Otherwise, list all matching patch names to stderr and fail.</p> <h2>AUTHOR</h2>
<p>Written by Josef &quot;Jeff&quot; Sipek &lt;<b>jeffpc@josefsipek.net</b>[1]&gt;</p> <h2>DOCUMENTATION</h2>
<p>Documentation by Brandon Philips &lt;<b>brandon@ifup.org</b>[2]&gt;</p> <h2>GUILT</h2>
<p>Part of the <b><a href="/docs/linux/man/7-guilt/">guilt</a></b>(7) suite (Generated for Guilt v0.36)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>jeffpc@josefsipek.net</dd>
</dl>
<p>mailto:jeffpc@josefsipek.net</p>
<dl> 
<dt> 2.</dt> 
<dd>brandon@ifup.org</dd>
</dl>
<p>mailto:brandon@ifup.org</p>
