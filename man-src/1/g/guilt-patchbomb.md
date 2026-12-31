---

title: "guilt-patchbomb(1)"
name: "guilt-patchbomb"
section: "1"
letter: "g"
url: "/docs/linux/man/1-guilt-patchbomb/"
description: "guilt-patchbomb – Email a series of commits interactively"
---

<p>guilt-patchbomb – Email a series of commits interactively</p> <h2>SYNOPSIS</h2>
<pre><code>guilt patchbomb [-n] [-s] [--in-reply-to &lt;msgid&gt;] [--git] [--subject-prefix &lt;prefix&gt;] [&lt;hash&gt; | &lt;since&gt;..[&lt;until&gt;] | ..&lt;until&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>Send a series of commits via email asking for To, CC and other information interactively.</p> <h2>OPTIONS</h2>
<p>-n</p>
<p>Don’t send</p>
<p>-s</p>
<p>Don’t add additional repository committer sign-offs to the patch. This allows the sign-off chain to be fully expressed in the commit messages and not changed by the act of sending a patchbomb.</p>
<p>--in-reply-to &lt;msgid&gt;</p>
<p>Set the In-reply-to header to the specified message id. This allows the patches to be sent as replies to an arbitrary message.</p>
<p>--git</p>
<p>Generate a patch which uses all the features offered by the git diff format (e.g., rename and copy detection).</p>
<p>--subject-prefix &lt;prefix&gt;</p>
<p>Rather than using the standard [PATCH] prefix in the subject line, use [&lt;prefix&gt;] instead.</p>
<p>&lt;hash&gt;</p>
<p>Only the specified revision.</p>
<p>&lt;since&gt;..[&lt;until&gt;]</p>
<p>Revisions starting from <i>&lt;since&gt;</i> until <i>&lt;until&gt;</i>. The <i>&lt;since&gt;</i> revision it self is NOT included, while <i>&lt;until&gt;</i> is. If <i>&lt;until&gt;</i> is not specified, it is assumed to be HEAD.</p>
<p>..&lt;until&gt;</p>
<p>All revisions until the <i>&lt;until&gt;</i> revision (inclusive).</p> <h2>AUTHOR</h2>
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
