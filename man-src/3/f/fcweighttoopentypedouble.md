---
title: "fcweighttoopentypedouble(3)"
name: "fcweighttoopentypedouble"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcweighttoopentypedouble/"
description: "FcWeightToOpenTypeDouble – Convert from fontconfig weight values to OpenType ones"
---

<p>FcWeightToOpenTypeDouble – Convert from fontconfig weight values to OpenType ones</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
double FcWeightToOpenTypeDouble (double ot_weight);</code></pre><h2>DESCRIPTION</h2>
<p><b>FcWeightToOpenTypeDouble</b> is the inverse of <b>FcWeightFromOpenType</b>. If the input is less than FC_WEIGHT_THIN or greater than FC_WEIGHT_EXTRABLACK, returns -1. Otherwise returns a number in the range 1 to 1000.</p> <h2>SINCE</h2>
<p>version 2.12.92</p>
