---

title: "guilt-delete(1)"
name: "guilt-delete"
section: "1"
letter: "g"
url: "/docs/linux/man/1-guilt-delete/"
description: "guilt-delete – Delete a patch"
---

<p>guilt-delete – Delete a patch</p> <h2>SYNOPSIS</h2>
<pre><code>guilt delete [-f] &lt;patchname&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Delete an unapplied patch from the series.</p> <h2>OPTIONS</h2>
<p>-f</p>
<p>Remove the patch from the series and disk</p>
<p>&lt;patchname&gt;</p>
<p>Name of the patch to delete.</p> <h2>EXAMPLES</h2>
<p>Delete a patch called <i>foobar</i>:</p>

 <pre>$ guilt delete foobar</pre> <h2>AUTHOR</h2>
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
