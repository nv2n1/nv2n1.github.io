---
title: "fcatomicdeletenew(3)"
name: "fcatomicdeletenew"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcatomicdeletenew/"
description: "FcAtomicDeleteNew – delete new file"
---

<p>FcAtomicDeleteNew – delete new file</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
void FcAtomicDeleteNew (FcAtomic *atomic);</code></pre><h2>DESCRIPTION</h2>
<p>Deletes the new file. Used in error recovery to back out changes.</p>
