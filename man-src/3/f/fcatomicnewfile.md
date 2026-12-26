---
title: "fcatomicnewfile(3)"
name: "fcatomicnewfile"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcatomicnewfile/"
description: "FcAtomicNewFile – return new temporary file name"
---

<p>FcAtomicNewFile – return new temporary file name</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
FcChar8 * FcAtomicNewFile (FcAtomic *atomic);</code></pre><h2>DESCRIPTION</h2>
<p>Returns the filename for writing a new version of the file referenced by <i>atomic</i>.</p>
