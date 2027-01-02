---
title: "powercap-info(1)"
name: "powercap-info"
section: "1"
letter: "p"
url: "/docs/linux/man/1-powercap-info/"
description: "powercap-info – get information from the Linux power capping framework"
---

<p>powercap-info – get information from the Linux power capping framework</p> <h2>SYNPOSIS</h2>
<p><b>powercap-info</b> [<i>NAME</i> [<i>OPTION</i>]...] [<b>-hv</b>]</p> <h2>DESCRIPTION</h2>
<p>Prints configurations for powercap control types.</p>
<p>Output can be filtered by specifying a control type <i>NAME</i> and <i>OPTION</i> flags.</p>
<p>A control type <i>NAME</i> must not be empty or contain a '.' or '/'.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h,</b> <b>--help</b></dt> 
<dd>Prints the help screen</dd> 
<dt><b>-v,</b> <b>--verbose</b></dt> 
<dd>Print errors when files cannot be read</dd> 
<dt><b>-p,</b> <b>--control-type</b>=<i>NAME</i></dt> 
<dd>Deprecated, provide <i>NAME</i> as the first positional argument instead.</dd>
</dl>
<p>All remaining options below require a control type <i>NAME</i>:</p>
<dl> 
<dt><b>-z,</b> <b>--zone=</b><i>ZONE(S)</i></dt> 
<dd>The zone/subzone numbers in the control type's powercap tree (control type's root by default). Separate zones/subzones with a colon. E.g., for zone 0, subzone 2: <br/> <b>-z 0:2</b> <br/> Ending with a colon prevents output for subzones. E.g., for zone 0, but not subzones: <br/> <b>-z 0:</b></dd> 
<dt><b>-c,</b> <b>--constraint</b>=<i>CONSTRAINT</i></dt> 
<dd>The constraint number</dd> 
<dt>All remaining options below are mutually exclusive:</dt> 
 
<dt><b>-E,</b> <b>--enabled</b></dt> 
<dd>Print control type enabled/disabled status</dd> 
<dt><b>-n,</b> <b>--nzones</b></dt> 
<dd>Print the number of zones (control type's root by default; within the -z/--zone level, if set)</dd>
</dl>
<p>The following are zone-level arguments and require -z/--zone:</p>
<dl> 
<dt><b>-N,</b> <b>--nconstraints</b></dt> 
<dd>Print the number of zone constraints</dd> 
<dt><b>-j,</b> <b>--z-energy</b></dt> 
<dd>Print zone energy counter</dd> 
<dt><b>-J,</b> <b>--z-max-energy-range</b></dt> 
<dd>Print zone maximum energy counter range</dd> 
<dt><b>-w,</b> <b>--z-power</b></dt> 
<dd>Print zone current power</dd> 
<dt><b>-W,</b> <b>--z-max-power-range</b></dt> 
<dd>Print zone maximum current power range</dd> 
<dt><b>-e,</b> <b>--z-enabled</b></dt> 
<dd>Print zone enabled/disabled status</dd> 
<dt><b>-x,</b> <b>--z-name</b></dt> 
<dd>Print zone name</dd>
</dl>
<p>The following are constraint-level arguments and require -z/--zone and -c/--constraint:</p>
<dl> 
<dt><b>-l,</b> <b>--c-power-limit</b></dt> 
<dd>Print constraint power limit</dd> 
<dt><b>-s,</b> <b>--c-time-window</b></dt> 
<dd>Print constraint time window</dd> 
<dt><b>-U,</b> <b>--c-max-power</b></dt> 
<dd>Print constraint maximum allowed power</dd> 
<dt><b>-u,</b> <b>--c-min-power</b></dt> 
<dd>Print constraint minimum allowed power</dd> 
<dt><b>-T,</b> <b>--c-max-time-window</b></dt> 
<dd>Print constraint maximum allowed time window</dd> 
<dt><b>-t,</b> <b>--c-min-time-window</b></dt> 
<dd>Print constraint minimum allowed time window</dd> 
<dt><b>-y,</b> <b>--c-name</b></dt> 
<dd>Print constraint name</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt><b>powercap-info</b></dt> 
<dd>Print all zones for all control types.</dd> 
<dt><b>powercap-info intel-rapl</b></dt> 
<dd>Print all zones for the <i>intel-rapl</i> control type.</dd> 
<dt><b>powercap-info intel-rapl -z 0</b></dt> 
<dd>Print only zone 0 for the <i>intel-rapl</i> control type.</dd> 
<dt><b>powercap-info intel-rapl -z 0:1</b></dt> 
<dd>Print zone 0, subzone 1 for the <i>intel-rapl</i> control type.</dd> 
<dt><b>powercap-info intel-rapl -z 0 -c 1</b></dt> 
<dd>Print zone 0, constraint 1 for the <i>intel-rapl</i> control type.</dd> 
<dt><b>powercap-info intel-rapl -z 0 -j</b></dt> 
<dd>Print the energy counter for zone 0 for the <i>intel-rapl</i> control type.</dd> 
<dt><b>powercap-info intel-rapl -z 1:0 -c 0 -l</b></dt> 
<dd>Print the power limit for zone 1, subzone 0, constraint 0 for the <i>intel-rapl</i> control type.</dd>
</dl> <h2>REMARKS</h2>
<p>Some fields are optional and/or may require administrative (super-user) privileges to read. <br/> Fields will only be printed if they are available and readable, unless -v/--verbose is set. <br/> If no subzone/constraint-specific outputs are requested, all available zones and constraints will be shown.</p>
<p>Energy units: microjoules (uJ) <br/> Power units: microwatts (uW) <br/> Time units: microseconds (us)</p> <h2>BUGS</h2>
<p>Report bugs upstream at &lt;https://github.com/powercap/powercap&gt;</p> <h2>FILES</h2>
<pre><i>/sys/devices/virtual/powercap/*</i>
<i>/sys/class/powercap/*</i></pre> <h2>AUTHORS</h2>
<pre>Connor Imes &lt;connor.k.imes@gmail.com&gt;</pre> <h2>SEE ALSO</h2>
<p><b>powercap-set</b>(1)</p>
