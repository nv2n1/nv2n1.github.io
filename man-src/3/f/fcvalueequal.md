---
title: "fcvalueequal(3)"
name: "fcvalueequal"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcvalueequal/"
description: "FcValueEqual – Test two values for equality"
---

<p>FcValueEqual – Test two values for equality</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
FcBool FcValueEqual (FcValue v_a, FcValue v_b);</code></pre><h2>DESCRIPTION</h2>
<p>Compares two values. Integers and Doubles are compared as numbers; otherwise the two values have to be the same type to be considered equal. Strings are compared ignoring case.</p>
