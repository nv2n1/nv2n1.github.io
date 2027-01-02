---
title: "spike2sdf(1)"
name: "spike2sdf"
section: "1"
letter: "s"
url: "/docs/linux/man/1-spike2sdf/"
description: "spike2sdf – compute SDF (spike density function)."
---

<p>	spike2sdf -- compute SDF (spike density function).</p> <h2>SYNOPSIS</h2>
<pre><code>spike2sdf fname period sigma restrict_window</code></pre><h2>DESCRIPTION</h2>
<p>Spike2sdf computes spike density function for a spiking timeline, sampling every <b>period</b> using a Gaussian with <b>sigma</b> considering spikes from <b>restrict_window</b> msec centred at sampling point.</p>
<p>SDF is calculated as a sum of exp(- dt_i^2 / sigma^2), where dt_i is sampling point to spike time distance.</p>
 <h2>SEE ALSO</h2>
<p>cnrun(1), varfold(1).</p>
 <h2>AUTHOR</h2>
<p>Andrei Zavada (johnhommer@gmail.com).</p>
