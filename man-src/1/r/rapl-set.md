---
title: "rapl-set(1)"
name: "rapl-set"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rapl-set/"
description: "rapl-set – set RAPL configurations"
---

<p>rapl-set – set RAPL configurations</p> <h2>SYNPOSIS</h2>
<p><b>rapl-set</b> [<i>OPTION</i>]...</p> <h2>DESCRIPTION</h2>
<p>This utility is deprecated, use <b>powercap-set</b>(1) instead.</p>
<p>Sets Intel Running Average Power Limit (RAPL) configurations.</p>
<p>Note that the -p and -z options are different from <b>powercap-set</b>(1).</p>
<p>This software requires an Intel processor (Sandy Bridge or newer), Linux kernel 3.13 or newer compiled with <b>CONFIG_POWERCAP</b> and <b>CONFIG_INTEL_RAPL</b> enabled, and the <b>intel_rapl</b> kernel module to be loaded.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h,</b> <b>--help</b></dt> 
<dd>Prints out the help screen</dd> 
<dt><b>-p,</b> <b>--zone</b>=<i>ZONE</i></dt> 
<dd>The zone number (0 by default)</dd> 
<dt><b>-p,</b> <b>--package</b>=<i>PACKAGE</i></dt> 
<dd>Deprecated, use --zone instead</dd> 
<dt><b>-z,</b> <b>--subzone=</b><i>SUBZONE</i></dt> 
<dd>The subzone number (none by default)</dd> 
<dt><b>-c,</b> <b>--constraint</b>=<i>CONSTRAINT</i></dt> 
<dd>The constraint number (none by default)</dd>
</dl>
<p>The following zone-level arguments may be used together (-z/--subzone is optional):</p>
<dl> 
<dt><b>-j,</b> <b>--z-energy</b></dt> 
<dd>Reset zone energy counter</dd> 
<dt><b>-e,</b> <b>--z-enabled=1|0</b></dt> 
<dd>Enable/disable a zone</dd>
</dl>
<p>The following constraint-level arguments may be used together and require -c/--constraint (-z/--subzone is optional):</p>
<dl> 
<dt><b>-l,</b> <b>--c-power-limit=UW</b></dt> 
<dd>Set constraint power limit</dd> 
<dt><b>-s,</b> <b>--c-time-window=US</b></dt> 
<dd>Set constraint time window</dd>
</dl> <h2>EXAMPLES</h2>
<p>Note that -p/--zone=0 is used by default, allowing for simpler commands on single-socket systems.</p>
<dl> 
<dt><b>rapl-set -e 1</b></dt> 
<dd>Enable zone 0 (implicitly), which is usually named <b>package-0</b>.</dd> 
<dt><b>rapl-set -p 0 -e 1</b></dt> 
<dd>Enable zone 0 (explicitly).</dd> 
<dt><b>rapl-set -p 0 -z 1 -e 1</b></dt> 
<dd>Enable zone 0, subzone 1, which is usually the <b>uncore</b> or <b>dram</b> subzone of <b>package-0</b>, depending on the system.</dd> 
<dt><b>rapl-set -p 0 -c 1 -l 25000000</b></dt> 
<dd>Set a power cap of 25 Watts (25000000 uW) on zone 0, constraint 1, which is usually the <b>short_term</b> constraint for <b>package-0</b>.</dd> 
<dt><b>rapl-set -p 1 -z 0 -c 0 -l 15000000 -s 976</b></dt> 
<dd>Set a power cap of 15 Watts (15000000 uW) and time window of 976 microseconds on zone 1, subzone 0, constraint 0, which is usually the <b>long_term</b> (and only) constraint for the <b>core</b> subzone of <b>package-1</b> (a multi-socket system).</dd>
</dl> <h2>REMARKS</h2>
<p>Administrative (root) privileges are usually needed to use <b>rapl-set</b>.</p>
<p>Setting constraint power cap and/or time limit values does not enable or disable a zone/subzone - the -e/--z-enabled flag must be set explicitly.</p>
<p>Power units: microwatts (uW) <br/> Time units: microseconds (us)</p> <h2>BUGS</h2>
<p>The following are behavioral quirks due to the kernel interface or abnormalities in some hardware. They are not bugs in <b>rapl-set</b> and should not be reported as such.</p>
<p>The kernel is not guaranteed to accept power limit and time window values exactly as specified. Values may be rounded due to how they are encoded in Model-Specific Registers. This rounding error is usually small within normal operating ranges, but can be significant at the extremes.</p>
<p>Some systems may not accept time window values correctly, requiring a system reboot to reset the time window to the default value.</p>
<p>Values returned by the kernel, e.g., by rapl-info(1), sometimes lose accuracy from the actual stored value due to integer rounding. For example, the kernel may return a time window value of 7812 us, when in fact the actual stored value is 7812.5 us. Writing back an integer value returned by the kernel may cause unexpected changes to its stored value due to these rounding problems.</p>
<p>At the time of this writing, some features in the powercap interface are not supported by RAPL. Resetting a zone energy counter (-j/--z-energy) may result in an EACCES (Permission denied) error due to the energy_uj file being read-only.</p>
<p>Some systems may not allow disabling package-level zones/constraints.</p>
<p>It is possible for packages on multi-socket systems to be indexed out of order by the kernel. For example, the package at index 0 (<b>-p 0</b>) could actually be named <b>package-1</b> while the package at index 1 (<b>-p 1</b>) is named <b>package-0</b>. If this matters to the user, it is their responsibility to check before setting values, e.g., using rapl-info(1).</p>
<p>Report bugs upstream at &lt;https://github.com/powercap/powercap&gt;</p> <h2>FILES</h2>
<pre><i>/sys/devices/virtual/powercap/intel-rapl/*</i>
<i>/sys/class/powercap/intel-rapl/*</i></pre> <h2>AUTHORS</h2>
<pre>Connor Imes &lt;connor.k.imes@gmail.com&gt;</pre> <h2>SEE ALSO</h2>
<p><b>powercap-info</b>(1), <b>powercap-set</b>(1), <b>rapl-info</b>(1)</p>
