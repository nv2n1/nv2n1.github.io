---
title: "powercap-set(1)"
name: "powercap-set"
section: "1"
letter: "p"
url: "/docs/linux/man/1-powercap-set/"
description: "powercap-set – manage power capping devices with the Linux power capping framework"
---

<p>powercap-set – manage power capping devices with the Linux power capping framework</p> <h2>SYNPOSIS</h2>
<p><b>powercap-set</b> <i>NAME</i> [<i>OPTION</i>]...</p> <h2>DESCRIPTION</h2>
<p>Sets configurations for a powercap control type.</p>
<p>The control type <i>NAME</i> must not be empty or contain a '.' or '/'.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h,</b> <b>--help</b></dt> 
<dd>Prints the help screen</dd> 
<dt><b>-p,</b> <b>--control-type</b>=<i>NAME</i></dt> 
<dd>Deprecated, provide <i>NAME</i> as the first positional argument instead.</dd> 
<dt><b>-z,</b> <b>--zone=</b><i>ZONE(S)</i></dt> 
<dd>The zone/subzone numbers in the control type's powercap tree. Separate zones/subzones with a colon. E.g., for zone 0, subzone 2: <br/> <b>-z 0:2</b></dd> 
<dt><b>-c,</b> <b>--constraint</b>=<i>CONSTRAINT</i></dt> 
<dd>The constraint number (none by default)</dd> 
<dt><b>-E,</b> <b>--enabled=1|0</b></dt> 
<dd>Enable/disable a control type</dd>
</dl>
<p>The following zone-level arguments may be used together and require -z/--zone:</p>
<dl> 
<dt><b>-j,</b> <b>--z-energy</b></dt> 
<dd>Reset zone energy counter</dd> 
<dt><b>-e,</b> <b>--z-enabled=1|0</b></dt> 
<dd>Enable/disable a zone</dd>
</dl>
<p>The following constraint-level arguments may be used together and require -z/--zone and -c/--constraint:</p>
<dl> 
<dt><b>-l,</b> <b>--c-power-limit=UW</b></dt> 
<dd>Set constraint power limit</dd> 
<dt><b>-s,</b> <b>--c-time-window=US</b></dt> 
<dd>Set constraint time window</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt><b>powercap-set intel-rapl -z 0 -e 1</b></dt> 
<dd>Enable zone 0 for the <i>intel-rapl</i> control type.</dd> 
<dt><b>powercap-set intel-rapl -z 0:1 -e 1</b></dt> 
<dd>Enable zone 0, subzone 1 for the <i>intel-rapl</i> control type.</dd> 
<dt><b>powercap-set intel-rapl -z 0 -c 1 -l 25000000</b></dt> 
<dd>Set a power cap of 25 Watts (25000000 uW) on zone 0, constraint 1 for the <i>intel-rapl</i> control type.</dd> 
<dt><b>powercap-set intel-rapl -z 1:0 -c 0 -l 15000000 -s 976</b></dt> 
<dd>Set a power cap of 15 Watts (15000000 uW) and time window of 976 microseconds on zone 1, subzone 0, constraint 0 for the <i>intel-rapl</i> control type.</dd>
</dl> <h2>REMARKS</h2>
<p>Administrative (root) privileges are usually needed to use <b>powercap-set</b>.</p>
<p>Setting constraint power cap and/or time limit values may not enable or disable a zone/subzone - set the -e/--z-enabled flag explicitly.</p>
<p>The kernel may round power limits and time windows to discrete values supported by the hardware, e.g., 28 seconds might round to 27983872 microseconds.</p>
<p>Power units: microwatts (uW) <br/> Time units: microseconds (us)</p> <h2>BUGS</h2>
<p>Report bugs upstream at &lt;https://github.com/powercap/powercap&gt;</p> <h2>FILES</h2>
<pre><i>/sys/devices/virtual/powercap/*</i>
<i>/sys/class/powercap/*</i></pre> <h2>AUTHORS</h2>
<pre>Connor Imes &lt;connor.k.imes@gmail.com&gt;</pre> <h2>SEE ALSO</h2>
<p><b>powercap-info</b>(1)</p>
