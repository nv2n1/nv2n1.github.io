---

title: "guilt-graph(1)"
name: "guilt-graph"
section: "1"
letter: "g"
url: "/docs/linux/man/1-guilt-graph/"
description: "guilt-graph – Create a patch dependency graph"
---

<p>guilt-graph – Create a patch dependency graph</p> <h2>SYNOPSIS</h2>
<pre><code>guilt graph [-x exclude-pattern]... [&lt;patchname&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>Create a <a href="/docs/linux/man/1-dot/">dot</a>(1) directed graph showing the dependencies between applied patches.</p> <h2>OPTIONS</h2>
<p>-x &lt;pattern&gt;</p>
<p>Ignore files that matches the given grep pattern. Can be repeated to ignore several files. This can be useful to ignore for instance ChangeLog files that every commit modifies.</p>
<p>&lt;patchname&gt;</p>
<p>Instead of starting with the topmost applied patch, start with &lt;patchname&gt;.</p> <h2>AUTHOR</h2>
<p>Written by Josef &quot;Jeff&quot; Sipek &lt;<b>jeffpc@josefsipek.net</b>[1]&gt;</p> <h2>DOCUMENTATION</h2>
<p>Documentation by Josef &quot;Jeff&quot; Sipek &lt;<b>jeffpc@josefsipek.net</b>[1]&gt;</p> <h2>GUILT</h2>
<p>Part of the <b><a href="/docs/linux/man/7-guilt/">guilt</a></b>(7) suite (Generated for Guilt v0.36)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>jeffpc@josefsipek.net</dd>
</dl>
<p>mailto:jeffpc@josefsipek.net</p>
