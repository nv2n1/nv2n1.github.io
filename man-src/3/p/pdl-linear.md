---
title: "PDL::Linear(3)"
name: "pdl-linear"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdl-linear/"
description: "PDL::Filter::Linear – linear filtering for PDL"
---

<p>PDL::Filter::Linear – linear filtering for PDL</p> <h2>SYNOPSIS</h2>
<pre><code>        $x = PDL::Filter::Linear-&gt;new(
                {Weights =&gt; $v,
                 Point =&gt; 10});
        $y = PDL::Filter::Gaussian-&gt;new(15,2); # 15 points, 2 std devn.
        ($pred,$corrslic) = $x-&gt;predict($dat);</code></pre><h2>DESCRIPTION</h2>
<p>A wrapper for generic linear filters. Just for convenience. This should in the future use DataPresenter.</p>
<p>Also, this class should at some point learn to do FFT whenever it is useful.</p>
