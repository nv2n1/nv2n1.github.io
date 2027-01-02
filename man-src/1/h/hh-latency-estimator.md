---
title: "hh-latency-estimator(1)"
name: "hh-latency-estimator"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hh-latency-estimator/"
description: "hh-latency-estimator – estimate spike latency of a HH neuron"
---

<p>	hh-latency-estimator -- estimate spike latency of a HH neuron</p> <h2>SYNOPSIS</h2>
<pre><code>hh-latency-estimator [-f.. | -l...] [-y... -o -cnt -Tname -Sname -h]</code></pre><h2>DESCRIPTION</h2>
<p><b>hh-latency-estimator</b> constructs a one-neuron model consisting of a Hodgkin-Huxley neuron receiving excitation from a Pulse or Poisson oscillator. The HH neuron and the synapse are set up with parameters as specified (see option -y) and run to the first spike, recording the latency, a number of times.</p>
 <h2>OPTIONS</h2>
<ul> <li><b>-f</b><i>min</i>:<i>inc</i>:<i>max</i> Use a DotPulse oscillator, with these values for f (double), or</li> <li><b>-f</b><i>min</i>:<i>inc</i>:<i>max</i> Use a DotPoisson oscillator, with these values for lambda (double).</li> <li><b>-yg</b><i>val</i></li> <li><b>-yb</b><i>val</i></li> <li><b>-yr</b><i>val</i> Synapse parameters: <i>gsyn</i> (required), <i>beta</i> and <i>trel</i>, resp.</li> <li><b>-c</b> <i>n</i> Repeat <i>n</i> times.</li> <li><b>-T</b> <i>file</i> Collect stats on irreg_cnt <i>file</i>.</li> <li><b>-S</b> <i>file</i> Collect stats on irreg_mags <i>file</i>.  </li>
</ul> <h2>SEE ALSO</h2>
<p>cnrun(1).</p>
 <h2>AUTHOR</h2>
<p>Andrei Zavada &lt;johnhommer@gmail.com&gt;.</p>
