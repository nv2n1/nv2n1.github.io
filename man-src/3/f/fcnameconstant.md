---
title: "fcnameconstant(3)"
name: "fcnameconstant"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcnameconstant/"
description: "FcNameConstant – Get the value for a symbolic constant"
---

<p>FcNameConstant – Get the value for a symbolic constant</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
FcBool FcNameConstant (FcChar8 *string, int *result);</code></pre><h2>DESCRIPTION</h2>
<p>Returns whether a symbolic constant with name <i>string</i> is registered, placing the value of the constant in <i>result</i> if present.</p>
