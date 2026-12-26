---
title: "fcatomiclock(3)"
name: "fcatomiclock"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcatomiclock/"
description: "FcAtomicLock – lock a file"
---

<p>FcAtomicLock – lock a file</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
FcBool FcAtomicLock (FcAtomic *atomic);</code></pre><h2>DESCRIPTION</h2>
<p>Attempts to lock the file referenced by <i>atomic</i>. Returns FcFalse if the file is already locked, else returns FcTrue and leaves the file locked.</p>
