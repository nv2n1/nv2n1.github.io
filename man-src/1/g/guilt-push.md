---

title: "guilt-push(1)"
name: "guilt-push"
section: "1"
letter: "g"
url: "/docs/linux/man/1-guilt-push/"
description: "guilt-push – Push patches onto the tree"
---

<p>guilt-push – Push patches onto the tree</p> <h2>SYNOPSIS</h2>
<pre><code>guilt push [ -f ] [-a | --all | -n &lt;num&gt; | &lt;patchname&gt;]</code></pre><h2>OPTIONS</h2>
<p>-f</p>
<p>Force the push if the patch doesn’t apply cleanly</p>
<p>--all, -a</p>
<p>Push all patches on the tree</p>
<p>-n &lt;num&gt;</p>
<p>Push specified number of patches</p>
<p>&lt;patchname&gt;</p>
<p>Push all patches up to and including this patch on the tree</p><p>If no patchname is given, push the next patch in the series onto the tree.</p><p>Exit with a non-zero exit status if requested to push more patches than there are in the series.</p> <h2>AUTHOR</h2>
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
