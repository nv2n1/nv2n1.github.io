---
title: "fcatomicreplaceorig(3)"
name: "fcatomicreplaceorig"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcatomicreplaceorig/"
description: "FcAtomicReplaceOrig – replace original with new"
---

<p>FcAtomicReplaceOrig – replace original with new</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
FcBool FcAtomicReplaceOrig (FcAtomic *atomic);</code></pre><h2>DESCRIPTION</h2>
<p>Replaces the original file referenced by <i>atomic</i> with the new file. Returns FcFalse if the file cannot be replaced due to permission issues in the filesystem. Otherwise returns FcTrue.</p>
