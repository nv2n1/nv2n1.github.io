---
title: "pwmset(1)"
name: "pwmset"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pwmset/"
description: "pwmset – Configures a PWM's output waveform"
---

<p>pwmset – Configures a PWM's output waveform</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>pwmset</code></td> <td>[<b>-c </b><i>chipno</i><b>]</b> [<b>-p </b><i>pwmno</i><b>]</b> [<b>-e</b>] [<b>-s </b><i>sleepns</i><b>]</b> [<b>-P </b><i>periodlength</i><b>]</b> [<b>-D </b><i>dutylength</i><b>]</b> [<b>-O </b><i>dutyoffset</i><b>]</b> [<b>-v</b>]</td> </tr>
</table><h2>Description</h2>
<p><i>pwmset</i>'s purpose is to configure a PWM device to emit a certain waveform. The PWM to program is specified by <i>chipno</i> and <i>pwmno</i>. The waveform is described by <i>periodlength</i>, <i>dutylength</i> and <i>dutyoffset</i>.</p> <h2>Options</h2>
<dl> 
<dt><b>-c </b><i>chipno</i></dt> 
<dd>Each PWM chip has an identifying chip number. <i>pwmset</i> configures a PWM line provided by chip number <i>chipno</i>. <i>chipno</i> defaults to 0.</dd> 
<dt><b>-p </b><i>pwmno</i></dt> 
<dd>Each PWM chip provides a number of PWM outputs. <i>pwmset</i> configures the <i>pwmno</i>th PWM output of the selected chip. <i>pwmno</i> defaults to 0.</dd> 
<dt><b>-e</b></dt> 
<dd>Requests that the specified waveform is implemented exactly. If this isn't possible, <i>pwmset</i> fails.</dd> 
<dt><b>-s </b><i>sleepns</i></dt> 
<dd>It is unspecified what happens with the PWM's output once control over it is given up. After the waveform is programmed, let <i>pwmset</i> keep control over the PWM for <i>sleepns</i> nanoseconds. The default value for <i>sleepns</i> is 5000000000, i.e. five seconds.</dd> 
<dt><b>-P </b><i>periodlength</i></dt> 
<dd><i>periodlength</i> in nanoseconds defines the length of the period of the waveform to be set.</dd> 
<dt><b>-D </b><i>dutylength</i></dt> 
<dd>in nanoseconds defines the length of the active part of the waveform to be set.</dd> 
<dt><b>-O </b><i>dutyoffset</i></dt> 
<dd>in nanoseconds defines the offset between the start of a period and the start of the period's active part.</dd> 
<dt><b>-v</b></dt> 
<dd>Emit some information during runtime.</dd>
</dl>
