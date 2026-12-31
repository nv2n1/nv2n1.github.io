---

title: "guilt-import-commit(1)"
name: "guilt-import-commit"
section: "1"
letter: "g"
url: "/docs/linux/man/1-guilt-import-commit/"
description: "guilt-import-commit – Import one or more commits as patches"
---

<p>guilt-import-commit – Import one or more commits as patches</p> <h2>SYNOPSIS</h2>
<pre><code>guilt import-commit [&lt;hash&gt; | &lt;since&gt;..[&lt;until&gt;] | ..&lt;until&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>Import one or more commits as individual patches.</p> <h2>OPTIONS</h2>
<p>&lt;hash&gt;</p>
<p>Only the specified revision.</p>
<p>&lt;since&gt;..[&lt;until&gt;]</p>
<p>Revisions starting from <i>&lt;since&gt;</i> until <i>&lt;until&gt;</i>. The <i>&lt;since&gt;</i> revision it self is NOT included, while <i>&lt;until&gt;</i> is. If <i>&lt;until&gt;</i> is not specified, it is assumed to be HEAD.</p>
<p>..&lt;until&gt;</p>
<p>All revisions until the <i>&lt;until&gt;</i> revision (inclusive).</p> <h2>AUTHOR</h2>
<p>Written by Josef &quot;Jeff&quot; Sipek &lt;<b>jeffpc@josefsipek.net</b>[1]&gt;</p> <h2>DOCUMENTATION</h2>
<p>Documentation by Josef &quot;Jeff&quot; Sipek &lt;<b>jeffpc@josefsipek.net</b>[1]&gt;</p> <h2>GUILT</h2>
<p>Part of the <b><a href="/docs/linux/man/7-guilt/">guilt</a></b>(7) suite (Generated for Guilt v0.36)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>jeffpc@josefsipek.net</dd>
</dl>
<p>mailto:jeffpc@josefsipek.net</p>
