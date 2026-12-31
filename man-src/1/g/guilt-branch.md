---

title: "guilt-branch(1)"
name: "guilt-branch"
section: "1"
letter: "g"
url: "/docs/linux/man/1-guilt-branch/"
description: "guilt-branch – Branch the entire patch series"
---

<p>guilt-branch – Branch the entire patch series</p> <h2>SYNOPSIS</h2>
<pre><code>guilt branch [&lt;new_name&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>Create a copy of the entire branch patch directory (.git/patches/&lt;branch&gt;) to (.git/patches/&lt;new_name&gt;), create a new git branch &lt;new_name&gt; and check it out.</p> <h2>OPTIONS</h2>
<p>&lt;new_name&gt;</p>
<p>The name of the new branch to create. If not specified, the current branch name is appended with the current year, month and day.</p> <h2>AUTHOR</h2>
<p>Written by Josef &quot;Jeff&quot; Sipek &lt;<b>jeffpc@josefsipek.net</b>[1]&gt;</p> <h2>DOCUMENTATION</h2>
<p>Documentation by Josef &quot;Jeff&quot; Sipek &lt;<b>jeffpc@josefsipek.net</b>[1]&gt;</p> <h2>GUILT</h2>
<p>Part of the <b><a href="/docs/linux/man/7-guilt/">guilt</a></b>(7) suite (Generated for Guilt v0.36)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>jeffpc@josefsipek.net</dd>
</dl>
<p>mailto:jeffpc@josefsipek.net</p>
