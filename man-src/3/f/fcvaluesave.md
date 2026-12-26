---
title: "fcvaluesave(3)"
name: "fcvaluesave"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcvaluesave/"
description: "FcValueSave – Copy a value"
---

<p>FcValueSave – Copy a value</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
FcValue FcValueSave (FcValue v);</code></pre><h2>DESCRIPTION</h2>
<p>Returns a copy of <i>v</i> duplicating any object referenced by it so that <i>v</i> may be safely destroyed without harming the new value.</p>
