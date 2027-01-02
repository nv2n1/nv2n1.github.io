---
title: "pwmround(1)"
name: "pwmround"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pwmround/"
description: "pwmround – Adapt a waveform to a PWM's actual capabilities"
---

<p>pwmround – Adapt a waveform to a PWM's actual capabilities</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>pwmround</code></td> <td>[<b>-c </b><i>chipno</i><b>]</b> [<b>-p </b><i>pwmno</i><b>]</b> [<b>-P </b><i>periodlength</i><b>]</b> [<b>-D </b><i>dutylength</i><b>]</b> [<b>-O </b><i>dutyoffset</i><b>]</b> [<b>-v</b>]</td> </tr>
</table><h2>Description</h2>
<p>Typically a PWM cannot implement each and every waveform. <i>pwmround</i> queries the PWM output specified by <i>chipno</i> and <i>pwmno</i> what the waveform will be actually implemented for a given request.</p>
<p>The waveform to be adapted is described by <i>periodlength</i>, <i>dutylength</i> and <i>dutyoffset</i>.</p> <h2>Options</h2>
<dl> 
<dt><b>-c </b><i>chipno</i></dt> 
<dd>Each PWM chip has an identifying chip number. <i>pwmset</i> configures a PWM line provided by chip number <i>chipno</i>. <i>chipno</i> defaults to 0.</dd> 
<dt><b>-p </b><i>pwmno</i></dt> 
<dd>Each PWM chip provides a number of PWM outputs. <i>pwmset</i> configures the <i>pwmno</i>th PWM output of the selected chip. <i>pwmno</i> defaults to 0.</dd> 
<dt><b>-P </b><i>periodlength</i></dt> 
<dd><i>periodlength</i> in nanoseconds defines the length of the period of the waveform to be adapted to the PWM's capabilities.</dd> 
<dt><b>-D </b><i>dutylength</i></dt> 
<dd>in nanoseconds defines the length of the active part of the waveform to be adapted to the PWM's capabilities.</dd> 
<dt><b>-O </b><i>dutyoffset</i></dt> 
<dd>in nanoseconds defines the offset between the start of a period and the start of the period's active part.</dd> 
<dt><b>-v</b></dt> 
<dd>Emit some information during runtime.</dd>
</dl>
