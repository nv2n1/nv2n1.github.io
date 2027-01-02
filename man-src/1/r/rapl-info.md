---
title: "rapl-info(1)"
name: "rapl-info"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rapl-info/"
description: "rapl-info – get RAPL configurations"
---

<p>rapl-info – get RAPL configurations</p> <h2>SYNPOSIS</h2>
<p><b>rapl-info</b> [<i>OPTION</i>]...</p> <h2>DESCRIPTION</h2>
<p>This utility is deprecated, use <b>powercap-info</b>(1) instead.</p>
<p>Prints out Intel Running Average Power Limit (RAPL) configurations.</p>
<p>Note that the -p and -z options are different from <b>powercap-info</b>(1).</p>
<p>This software requires an Intel processor (Sandy Bridge or newer), Linux kernel 3.13 or newer compiled with <b>CONFIG_POWERCAP</b> and <b>CONFIG_INTEL_RAPL</b> enabled, and the <b>intel_rapl</b> kernel module to be loaded.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h,</b> <b>--help</b></dt> 
<dd>Prints out the help screen</dd> 
<dt><b>-v,</b> <b>--verbose</b></dt> 
<dd>Print errors when files are not available</dd> 
<dt><b>-p,</b> <b>--zone</b>=<i>ZONE</i></dt> 
<dd>The zone number (none by default; 0 by default if using -z/--subzone and/or -c/--constraint). Ending with a colon prevents output for subzones. E.g., for zone 0, but not subzones: <br/> <b>-p 0:</b></dd> 
<dt><b>-p,</b> <b>--package</b>=<i>PACKAGE</i></dt> 
<dd>Deprecated, use --zone instead</dd> 
<dt><b>-z,</b> <b>--subzone=</b><i>SUBZONE</i></dt> 
<dd>The subzone number (none by default)</dd> 
<dt><b>-c,</b> <b>--constraint</b>=<i>CONSTRAINT</i></dt> 
<dd>The constraint number (none by default)</dd> 
<dt>All remaining options below are mutually exclusive:</dt> 
 
<dt><b>-n,</b> <b>--nzones</b></dt> 
<dd>Print the number of zones found, or the number of subzones found if -p/--zone is set</dd>
</dl>
<p>The following are zone-level arguments (-z/--subzone is optional):</p>
<dl> 
<dt><b>-j,</b> <b>--z-energy</b></dt> 
<dd>Print zone energy counter</dd> 
<dt><b>-J,</b> <b>--z-max-energy-range</b></dt> 
<dd>Print zone maximum energy counter range</dd> 
<dt><b>-w,</b> <b>--z-power</b></dt> 
<dd>Print zone current power</dd> 
<dt><b>-W,</b> <b>--z-max-power-range</b></dt> 
<dd>Print zone maximum current power range</dd> 
<dt><b>-e,</b> <b>--z-enabled</b></dt> 
<dd>Print zone enable/disabled status</dd> 
<dt><b>-x,</b> <b>--z-name</b></dt> 
<dd>Print zone name</dd>
</dl>
<p>The following are constraint-level arguments and require -c/--constraint (-z/--subzone is optional):</p>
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
<p>Note that -p/--zone=0 is used by default when also specifying -z/--subzone and/or -c/--constraint, allowing for simpler commands on single-socket systems.</p>
<dl> 
<dt><b>rapl-info</b></dt> 
<dd>Print all RAPL zones.</dd> 
<dt><b>rapl-info -p 0</b></dt> 
<dd>Print only zone 0, which is usually named <b>package-0</b>.</dd> 
<dt><b>rapl-info -p 0 -z 1</b></dt> 
<dd>Print zone 0, subzone 1, which is usually the <b>uncore</b> or <b>dram</b> subzone of <b>package-0</b>, depending on the system.</dd> 
<dt><b>rapl-info -p 0 -c 1</b></dt> 
<dd>Print zone 0, constraint 1, which is usually the <b>short_term</b> constraint for <b>package-0</b>.</dd> 
<dt><b>rapl-info -p 0 -j</b></dt> 
<dd>Print the energy counter for zone 0, which is usually named <b>package-0</b>.</dd> 
<dt><b>rapl-info -p 1 -z 0 -c 0 -l</b></dt> 
<dd>Print the power limit for zone 1, subzone 0, constraint 0, which is usually the <b>long_term</b> constraint for the <b>core</b> subzone of <b>package-1</b> (a multi-socket system).</dd>
</dl> <h2>REMARKS</h2>
<p>Some fields are optional and will only be printed if they are available unless -v/--verbose is set. <br/> If no zone/constraint-specific outputs are requested, all available zones and constraints will be shown.</p>
<p>Energy units: microjoules (uJ) <br/> Power units: microwatts (uW) <br/> Time units: microseconds (us)</p> <h2>BUGS</h2>
<p>The following are behavioral quirks due to the kernel interface or abnormalities in some hardware. They are not bugs in <b>rapl-info</b> and should not be reported as such.</p>
<p>Values returned by the kernel sometimes lose accuracy from the actual values stored in Model-Specific Registers due to integer rounding. For example, the kernel may return a time window value of 7812 us, when in fact the actual stored value is 7812.5 us. Writing back a value returned by the kernel, e.g., using rapl-set(1), may cause unexpected changes to its value due to these rounding problems.</p>
<p>At the time of this writing, some features in the powercap interface are not supported by RAPL. The following options may result in ENOENT (No such file or directory) errors: <br/> <b>-w/--z-power</b> <br/> <b>-W/--z-max-power-range</b> <br/> <b>-u/--c-min-power</b> <br/> <b>-T/--c-max-time-window</b> <br/> <b>-t/--c-min-time-window</b></p>
<p>On some systems, the constraint max_power_uw file, e.g., constraint_0_max_power_uw, is known to receive an ENODATA (No data available) error from the kernel for subzones. So even though the file exists, a value may not be printed for it.</p>
<p>It is possible for packages on multi-socket systems to be indexed out of order by the kernel. For example, the package at index 0 (<b>-p 0</b>) could actually be named <b>package-1</b> while the package at index 1 (<b>-p 1</b>) is named <b>package-0</b>.</p>
<p>Report bugs upstream at &lt;https://github.com/powercap/powercap&gt;</p> <h2>FILES</h2>
<pre><i>/sys/devices/virtual/powercap/intel-rapl/*</i>
<i>/sys/class/powercap/intel-rapl/*</i></pre> <h2>AUTHORS</h2>
<pre>Connor Imes &lt;connor.k.imes@gmail.com&gt;</pre> <h2>SEE ALSO</h2>
<p><b>powercap-info</b>(1), <b>powercap-set</b>(1), <b>rapl-set</b>(1)</p>
