---
title: "pwmtestperf(1)"
name: "pwmtestperf"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pwmtestperf/"
description: "pwmtestperf – Applies a simple test pattern to a PWM output"
---

<p>pwmtestperf – Applies a simple test pattern to a PWM output</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>pwmtestperf</code></td> <td>[<b>-c </b><i>chipno</i><b>]</b> [<b>-p </b><i>pwmno</i><b>]</b> [<b>-P </b><i>periodlength</i><b>]</b> [<b>-S </b><i>step</i><b>]</b> [<b>-v</b>]</td> </tr>
</table><h2>Description</h2>
<p><i>pwmtestperf</i> is a debug tool to test repeated setting of the output waveform emitted by a PWM. The PWM that is used by this test is specified by <i>chipno</i> and <i>pwmno</i>.</p>
<p>The fixed period is specified by <i>periodlength</i> and the duty length is increased in each steps by <i>step</i> up from 0 to <i>periodlength</i>. (If <i>step</i> is negative, it decreases from <i>periodlength</i> to 0.</p> <h2>Options</h2>
<dl> 
<dt><b>-c </b><i>chipno</i></dt> 
<dd>Each PWM chip has an identifying chip number. <i>pwmtestperf</i> configures a PWM line provided by chip number <i>chipno</i>. <i>chipno</i> defaults to 0.</dd> 
<dt><b>-p </b><i>pwmno</i></dt> 
<dd>Each PWM chip provides a number of PWM outputs. <i>pwmtestperf</i> configures the <i>pwmno</i>th PWM output of the selected chip. <i>pwmno</i> defaults to 0.</dd> 
<dt><b>-P </b><i>periodlength</i></dt> 
<dd><i>periodlength</i> in nanoseconds defines the length of the periods of the waveform to be set.</dd> 
<dt><b>-S </b><i>step</i></dt> 
<dd>in nanoseconds defines the step the duty length is increased in each step. (Or decreased if negative.)</dd> 
<dt><b>-v</b></dt> 
<dd>Emit some information during runtime.</dd>
</dl>
