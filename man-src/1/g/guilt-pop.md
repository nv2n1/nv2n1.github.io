---

title: "guilt-pop(1)"
name: "guilt-pop"
section: "1"
letter: "g"
url: "/docs/linux/man/1-guilt-pop/"
description: "guilt-pop – Pop patches from the tree"
---

<p>guilt-pop – Pop patches from the tree</p> <h2>SYNOPSIS</h2>
<pre><code>guilt pop [-f] [-a | --all | -n &lt;num&gt; | &lt;patchname&gt;]</code></pre><h2>OPTIONS</h2>
<p>--all, -a</p>
<p>Pop all patches off the tree</p>
<p>-f</p>
<p>Force; discards any unrefreshed changes</p>
<p>-n &lt;num&gt;</p>
<p>Push specified number of patches</p>
<p>&lt;patchname&gt;</p>
<p>Pop all patches up to and including this patch off the tree</p><p>If no patchname is given, pop the top-most patch.</p><p>Exit with a non-zero exit status if requested to pop more patches than there are on the stack.</p> <h2>AUTHOR</h2>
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
