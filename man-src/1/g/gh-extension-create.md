---
title: "gh-extension-create(1)"
name: "gh-extension-create"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gh-extension-create/"
description: "gh-extension-create – Create a new extension"
---

<p>gh-extension-create – Create a new extension</p>

 <h2>SYNOPSIS</h2>
<pre><code>gh extension create [&lt;name&gt;] [flags]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>--precompiled</b> <b>&lt;string&gt;</b></dt> 
<dd>Create a precompiled extension. Possible values: go, other   </dd>
</dl> <h2>EXAMPLE</h2>
<pre># Use interactively
gh extension create
# Create a script-based extension
gh extension create foobar
# Create a Go extension
gh extension create --precompiled=go foobar
# Create a non-Go precompiled extension
gh extension create --precompiled=other foobar
</pre>

 <h2>SEE ALSO</h2>
<p><b>gh-extension(1)</b></p>
