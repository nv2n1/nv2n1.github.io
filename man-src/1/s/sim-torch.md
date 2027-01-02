---
title: "sim-torch(1)"
name: "sim-torch"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sim-torch/"
description: "sim-torch – A simulated plasma torch"
---

<p>sim-torch – A simulated plasma torch</p> <h2>SYNOPSIS</h2>
<pre><code>loadusr Wn sim-torch sim-torch</code></pre><h2>DESCRIPTION</h2>
<p>A simulated plasma torch for arc-ok testing.</p>
<p><i>VERSION:</i> <br/> 0.1</p>

 <h2>PINS</h2>
<dl> 
<dt><b>sim-torch-rt.cut-noise-in float in (default: <i>0.75</i>)</b></dt> 
<dd>the maximum amount of noise during cutting (volts)</dd> 
<dt><b>sim-torch-rt.cycles-in s32 in (default: <i>200</i>)</b></dt> 
<dd>the number of cycles that the arc voltage overshoots the cut voltage (cycles)</dd> 
<dt><b>sim-torch-rt.on-delay-in s32 in (default: <i>10</i>)</b></dt> 
<dd>the time from turn on until overshoot begins (cycles)</dd> 
<dt><b>sim-torch-rt.offset-in float in </b></dt> 
<dd>the cut voltage offset(volts)</dd> 
<dt><b>sim-torch-rt.overshoot-in s32 in (default: <i>50</i>)</b></dt> 
<dd>the percentage of the cut voltage that the arc voltage overshoots (percent)</dd> 
<dt><b>sim-torch-rt.ramp-noise-in float in (default: <i>5</i>)</b></dt> 
<dd>the maximum amount of noise during overshoot (volts)</dd> 
<dt><b>sim-torch-rt.ramp-up-in s32 in (default: <i>80</i>)</b></dt> 
<dd>percent of 'cycles_in' that the arc voltage ramps up (percent)</dd> 
<dt><b>sim-torch-rt.start bit in </b></dt> 
<dd>start the arc</dd> 
<dt><b>sim-torch-rt.voltage-in float in (default: <i>100</i>)</b></dt> 
<dd>the cut voltage (volts)</dd> 
<dt><b>sim-torch-rt.voltage-out float out </b></dt> 
<dd>output voltage (volts)  </dd>
</dl> <h2>AUTHOR</h2>
<p>Phillip A Carter</p>
 <h2>LICENSE</h2>
<p>GPLv2 or greater</p>
