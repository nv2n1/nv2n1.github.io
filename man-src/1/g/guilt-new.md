---

title: "guilt-new(1)"
name: "guilt-new"
section: "1"
letter: "g"
url: "/docs/linux/man/1-guilt-new/"
description: "guilt-new – Create a new patch"
---

<p>guilt-new – Create a new patch</p> <h2>SYNOPSIS</h2>
<pre><code>guilt new [-f] [-s] [-e|-m message] &lt;patchname&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Create a new patch and push it on top of the stack. An optional patch description can be supplied either interactively on via the command line.</p> <h2>OPTIONS</h2>
<p>-f</p>
<p>Force patch creation if there are unrefreshed changes. These changes will get automatically imported into the new patch.</p>
<p>-s</p>
<p>Add a Signed-off-by with your committer identifier string to the patch message.</p>
<p>-e</p>
<p>Edit the patch message interactively. This option can be combined with -s to easily sign off on the patch.</p>
<p>-m &lt;message&gt;</p>
<p>The &quot;&lt;message&gt;&quot; string will used as the commit message. This option can be combined with -s to easily sign off on the patch.</p>
<p>&lt;patchname&gt;</p>
<p>Name of the patch to create. This must be a legal relative pathname string. For example, &quot;foo&quot;, &quot;foo/bar&quot;, and &quot;foo/bar/foobar&quot; are all valid.</p> <h2>EXAMPLES</h2>
<p>Create a new patch called <i>foobar</i>:</p>

 <pre>$ guilt new foobar</pre> <p>Create a patch called <i>foo</i> and supply a patch description interactively:</p>

 <pre>$ guilt new -e foo</pre> <p>Create a patch called <i>bar</i> with a provided patch description and sign off on the patch:</p>

 <pre>$ guilt new -s -m patch-fu bar</pre> <h2>AUTHOR</h2>
<p>Written by Josef &quot;Jeff&quot; Sipek &lt;<b>jeffpc@josefsipek.net</b>[1]&gt;</p> <h2>DOCUMENTATION</h2>
<p>Documentation by Josef &quot;Jeff&quot; Sipek &lt;<b>jeffpc@josefsipek.net</b>[1]&gt;</p> <h2>GUILT</h2>
<p>Part of the <b><a href="/docs/linux/man/7-guilt/">guilt</a></b>(7) suite (Generated for Guilt v0.36)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>jeffpc@josefsipek.net</dd>
</dl>
<p>mailto:jeffpc@josefsipek.net</p>
