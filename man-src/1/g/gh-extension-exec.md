---
title: "gh-extension-exec(1)"
name: "gh-extension-exec"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gh-extension-exec/"
description: "gh-extension-exec – Execute an installed extension"
---

<p>gh-extension-exec – Execute an installed extension</p>

 <h2>SYNOPSIS</h2>
<pre><code>gh extension exec &lt;name&gt; [args] [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Execute an extension using the short name. For example, if the extension repository is <b>owner/gh-extension</b>, you should pass <b>extension</b>. You can use this command when the short name conflicts with a core gh command.</p>

<p>All arguments after the extension name will be forwarded to the executable of the extension.</p>

 <h2>EXAMPLE</h2>
<pre># execute a label extension instead of the core gh label command
$ gh extension exec label
</pre>

 <h2>SEE ALSO</h2>
<p><b>gh-extension(1)</b></p>
