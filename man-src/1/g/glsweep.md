---
title: "glsweep(1)"
name: "glsweep"
section: "1"
letter: "g"
url: "/docs/linux/man/1-glsweep/"
description: "glsweep – a program generating log sweep and inverse filter."
---

<p><b>glsweep</b> - a program generating log sweep and inverse filter.</p> <h2>SYNOPSIS</h2>
<p>glsweep [parameters] sweepfile inversefile</p><p>Usage: glsweep rate amplitude hzstart hzend duration silence leadin leadout sweepfile inversefile</p><p>Example: glsweep 44100 0.5 10 21000 45 2 0.05 0.005 sweep.pcm inverse.pcm</p><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>glsweep</b> program. This manual page was written for the Debian distribution because the original program does not have a manual page.</p>
<p><b>glsweep</b> is program to perform accurate time aligned impulse response measurements.</p>
<p><b>glsweep</b> is based on the log sweep method for impulse response measurement, which is one of the most accurate, especially for acoustic measurements. This method is based on a special signal, which is a logarithmic sinusoidal sweep, that need to be reproduced through the system under test, and an inverse filter, which, when convolved with the measured log sweep, gives back the impulse response of the system.</p>
<p>The output format is the usual raw file with 32 bit IEEE floating point samples. If you need to convert the sweep generated using the example above to a 16 bit mono WAV file you can use SoX with a command line like this one:</p>
<p>sox -t f32 -r 44100 -c 1 sweep.pcm -t wav -c 1 sweep.wav</p> <h2>PARAMETERS</h2>
<p><b>rate:</b> reference sample rate <br/> <b>amplitude:</b> sweep amplitude <br/> <b>hzstart:</b> sweep start frequency <br/> <b>hzend:</b> sweep end frequency <br/> <b>duration:</b> sweep duration in seconds <br/> <b>silence:</b> leading and trailing silence duration in seconds <br/> <b>leadin:</b> leading window length as a fraction of duration <br/> <b>leadout:</b> trailing window length as a fraction of duration <br/> <b>sweepfile:</b> sweep file name <br/> <b>inversefile:</b> inverse sweep file name</p>
<p><b>Refer to html documentation for more details.</b></p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-sox/">sox</a>(1).</b></p> <h2>AUTHOR</h2>
<p>This manual page was written by Jaromír Mikeš &lt;mira.mikes@seznam.cz&gt;, for the Debian project (but may be used by others).</p>
