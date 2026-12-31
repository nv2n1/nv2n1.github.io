---

title: "guilt-rebase(1)"
name: "guilt-rebase"
section: "1"
letter: "g"
url: "/docs/linux/man/1-guilt-rebase/"
description: "guilt-rebase – Rebase pushed patches"
---

<p>guilt-rebase – Rebase pushed patches</p> <h2>SYNOPSIS</h2>
<pre><code>guilt rebase &lt;upstream&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Rebase pushed patches against an upstream branch.</p> <h2>OPTIONS</h2>
<p>&lt;upstream&gt;</p>
<p>Branch, tag, or a commit hash identifying upstream repository history.</p> <h2>EXAMPLES</h2>
<p>Rebase current tree against Linus’s 2.6 tree</p>

 <pre>$ git fetch git://git.kernel.org/pub/scm/linux/kernel/git/tovalds/linux-2.6.git
$ guilt rebase FETCH_HEAD</pre> <h2>AUTHOR</h2>
<p>Written by Josef &quot;Jeff&quot; Sipek &lt;<b>jeffpc@josefsipek.net</b>[1]&gt;</p> <h2>DOCUMENTATION</h2>
<p>Documentation by Josef &quot;Jeff&quot; Sipek &lt;<b>jeffpc@josefsipek.net</b>[1]&gt;</p> <h2>GUILT</h2>
<p>Part of the <b><a href="/docs/linux/man/7-guilt/">guilt</a></b>(7) suite (Generated for Guilt v0.36)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>jeffpc@josefsipek.net</dd>
</dl>
<p>mailto:jeffpc@josefsipek.net</p>
