---
title: "mhz(8)"
name: "mhz"
section: "8"
letter: "m"
url: "/docs/linux/man/8-mhz/"
description: "mhz – calulate processor clock rate"
---

<p>mhz – calulate processor clock rate</p> <h2>SYNOPSIS</h2>
<pre><code>mhz [-c]</code></pre><h2>DESCRIPTION</h2>
<p><b>mhz</b> calculates the processor clock rate and megahertz. It uses an unrolled, interlocked loop of adds or shifts. So far, superscalarness has been defeated on the tested processors (SuperSPARC, RIOS, Alpha).</p> <h2>OUTPUT</h2>
<p>Output format is either just the clock rate as a float (-c) or more verbose</p>
<p><b>39.80 Mhz, 25 nanosec clock</b></p>
<p><b>mhz</b> is described more completely in ``mhz: Anatomy of a microbenchmark'' in <i>Proceedings of 1998 USENIX Annual Technical Conference , June 1998.</i></p> <h2>SEE ALSO</h2>
<p>lmbench(8).</p> <h2>AUTHOR</h2>
<p>Carl Staelin and Larry McVoy</p>
<p>Comments, suggestions, and bug reports are always welcome.</p>
