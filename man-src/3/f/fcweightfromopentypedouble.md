---
title: "fcweightfromopentypedouble(3)"
name: "fcweightfromopentypedouble"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcweightfromopentypedouble/"
description: "FcWeightFromOpenTypeDouble – Convert from OpenType weight values to fontconfig ones"
---

<p>FcWeightFromOpenTypeDouble – Convert from OpenType weight values to fontconfig ones</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
double FcWeightFromOpenTypeDouble (double ot_weight);</code></pre><h2>DESCRIPTION</h2>
<p><b>FcWeightFromOpenTypeDouble</b> returns an double value to use with FC_WEIGHT, from an double in the 1..1000 range, resembling the numbers from OpenType specification's OS/2 usWeight numbers, which are also similar to CSS font-weight numbers. If input is negative, zero, or greater than 1000, returns -1. This function linearly interpolates between various FC_WEIGHT_* constants. As such, the returned value does not necessarily match any of the predefined constants.</p> <h2>SINCE</h2>
<p>version 2.12.92</p>
