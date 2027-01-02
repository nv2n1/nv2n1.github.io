---
title: "jetring-build(1)"
name: "jetring-build"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jetring-build/"
description: "jetring-build – applies changesets to produce a keyring"
---

<p>jetring-build – applies changesets to produce a keyring</p> <h2>SYNOPSIS</h2>
<pre><code>jetring-build [-i|-I] keyring.gpg dir</code></pre><h2>DESCRIPTION</h2>
<p>Applies the changesets in the specified jetring directory in order, to produce a keyring.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-i</b></dt> 
<dd>Only applies changesets added since the last time it was run.</dd> 
<dt><b>-I</b></dt> 
<dd>Applies changesets incrementally if the keyring exists, otherwise does a full rebuild.</dd>
</dl> <h2>AUTHOR</h2>
<p>Joey Hess, &lt;joey@kitenet.net&gt;.</p> <h2>SEE ALSO</h2>
<p><b>jetring</b>(7)</p>
