---
title: "lsconv(1)"
name: "lsconv"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lsconv/"
description: "lsconv – a program does Log Sweep convolution."
---

<p><b>lsconv</b> - a program does Log Sweep convolution.</p> <h2>SYNOPSIS</h2>
<p>lsconv [parameters] sweepfile inversefile</p><p>Usage: lsconv sweepfile inversefile outfile [refsweep mingain [dlstart]]</p><p>Example: lsconv sweep.pcm inverse.pcm impulse.pcm refchannel.pcm 0.1 0.8</p><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>lsconv</b> program. This manual page was written for the Debian distribution because the original program does not have a manual page.</p>
<p><b>lsconv</b> is program to perform accurate time aligned impulse response measurements.</p>
<p><b>lsconv</b> is based on the log sweep method for impulse response measurement, which is one of the most accurate, especially for acoustic measurements. This method is based on a special signal, which is a logarithmic sinusoidal sweep, that need to be reproduced through the system under test, and an inverse filter, which, when convolved with the measured log sweep, gives back the impulse response of the system.</p>
<p>Files used by <b>lsconv</b> must be in the raw 32 bit floating point format. Use for e.g. sox program for converting if needed.</p> <h2>PARAMETERS</h2>
<p><b>sweepfile:</b> sweep file name <br/> <b>inversefile:</b> inverse sweep file name <br/> <b>outfile:</b> output impulse response file <br/> <b>refsweep:</b> reference channel sweep file name <br/> <b>mingain:</b> min gain for reference channel inversion <br/> <b>dlstart:</b> dip limiting start for reference channel inversion</p>
<p><b>Refer to html documentation for more details.</b></p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-sox/">sox</a>(1).</b></p> <h2>AUTHOR</h2>
<p>This manual page was written by Jaromír Mikeš &lt;mira.mikes@seznam.cz&gt;, for the Debian project (but may be used by others).</p>
