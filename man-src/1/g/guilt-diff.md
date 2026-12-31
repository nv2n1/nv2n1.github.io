---

title: "guilt-diff(1)"
name: "guilt-diff"
section: "1"
letter: "g"
url: "/docs/linux/man/1-guilt-diff/"
description: "guilt-diff – Outputs various diffs"
---

<p>guilt-diff – Outputs various diffs</p> <h2>SYNOPSIS</h2>
<pre><code>guilt diff [-z] [&lt;path&gt;...]</code></pre><h2>DESCRIPTION</h2>
<p>Outputs top-most applied diff and any additional changes in the working directory to standard output.</p> <h2>OPTIONS</h2>
<p>-z</p>
<p>Output a interdiff against the top-most applied patch. This should produce the same diff as &quot;guilt new -f foo&quot;.</p>
<p>&lt;path&gt;...</p>
<p>Restrict diff output to a given set of files.</p> <h2>AUTHOR</h2>
<p>Written by Josef &quot;Jeff&quot; Sipek &lt;<b>jeffpc@josefsipek.net</b>[1]&gt;</p> <h2>DOCUMENTATION</h2>
<p>Documentation by Josef &quot;Jeff&quot; Sipek &lt;<b>jeffpc@josefsipek.net</b>[1]&gt;</p> <h2>GUILT</h2>
<p>Part of the <b><a href="/docs/linux/man/7-guilt/">guilt</a></b>(7) suite (Generated for Guilt v0.36)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>jeffpc@josefsipek.net</dd>
</dl>
<p>mailto:jeffpc@josefsipek.net</p>
