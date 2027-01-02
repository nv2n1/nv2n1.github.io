---
title: "infnoise-entcheck(1)"
name: "infnoise-entcheck"
section: "1"
letter: "i"
url: "/docs/linux/man/1-infnoise-entcheck/"
description: "entcheck – estimates the entropy of a stream"
---

<p>entcheck – estimates the entropy of a stream</p> <h2>SYNOPSIS</h2>
<pre><code>entcheck [-N &lt;bits&gt;] [-s &lt;streams&gt;]</code></pre><h2>DESCRIPTION</h2>
<p><b>entcheck</b> estimates the entropy of its standard input. It uses the previous <i>bits</i> bits (16 by default) to predict the next bit, and estimates the entropy based on the level of surprise, that is to say the base-2 logarithm of the probability of seeing the given string of bits.</p>
<p>In some scenarios, such as the output of an 8-bit DAC, some bits are special: entropy then needs to be predicted per bit over the width of the input data. The <b>-s</b> option sets the width of the input data in this case.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-N</b> &lt;<i>bits</i>&gt;</dt> 
<dd>specifies the number of <i>bits</i> to use to predict the next bit.</dd> 
<dt><b>-s</b> &lt;<i>streams</i>&gt;</dt> 
<dd>specifies the number of streams to use.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>infnoise</b>(8).</p>
