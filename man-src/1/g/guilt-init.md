---

title: "guilt-init(1)"
name: "guilt-init"
section: "1"
letter: "g"
url: "/docs/linux/man/1-guilt-init/"
description: "guilt-init – Initialize guilt for use in a git repository"
---

<p>guilt-init – Initialize guilt for use in a git repository</p> <h2>SYNOPSIS</h2>
<pre><code>guilt init</code></pre><h2>DESCRIPTION</h2>
<p>Initialize a git repository for use with guilt</p> <h2>EXAMPLES</h2>
<p>First, get a repository to work on. Here’s one that we’ll use as an example:</p>

 <pre>$ git clone git://git.kernel.org/pub/scm/linux/kernel/jsipek/guilt-hello.git</pre> <p>Now, it initialize the patches directory using guilt’s init command:</p>

 <pre>$ cd hello
$ guilt init</pre> <h2>AUTHOR</h2>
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
