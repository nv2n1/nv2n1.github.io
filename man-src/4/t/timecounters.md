---
title: "timecounters(4)"
name: "timecounters"
section: "4"
letter: "t"
url: "/docs/linux/man/4-timecounters/"
description: "timecounters – kernel time counters subsystem"
---

<p><code>timecounters</code> – kernel time counters subsystem</p> <h2>SYNOPSIS</h2>
<p>The kernel uses several types of time-related devices, such as: real time clocks, time counters and event timers. Real time clocks are responsible for tracking real world time, mostly when the system is down. Time counters are responsible for tracking purposes, when the system is running. Event timers are responsible for generating interrupts at a specified time or periodically, to run different time-based events. This page is about the second.</p><h2>DESCRIPTION</h2>
<p>Time counters are the lowest level of time tracking in the kernel. They provide monotonically increasing timestamps with known width and update frequency. They can overflow, drift, etc and so in raw form can be used only in very limited performance-critical places like the process scheduler.</p>
<p>More usable time is created by scaling the values read from the selected time counter and combining it with some offset, regularly updated by <code>tc_windup</code>() on <code>hardclock</code>() invocation.</p>
<p>Different platforms provide different kinds of timer hardware. The goal of the time counters subsystem is to provide a unified way to access that hardware.</p>
<p>Each driver implementing time counters registers them with the subsystem. It is possible to see the list of present time counters, via the <var>kern.timecounter</var> <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) variable:</p> <pre>kern.timecounter.choice: TSC-low(-100) HPET(950) i8254(0) ACPI-fast(900) dummy(-1000000)
kern.timecounter.tc.ACPI-fast.mask: 16777215
kern.timecounter.tc.ACPI-fast.counter: 13467909
kern.timecounter.tc.ACPI-fast.frequency: 3579545
kern.timecounter.tc.ACPI-fast.quality: 900
kern.timecounter.tc.i8254.mask: 65535
kern.timecounter.tc.i8254.counter: 62692
kern.timecounter.tc.i8254.frequency: 1193182
kern.timecounter.tc.i8254.quality: 0
kern.timecounter.tc.HPET.mask: 4294967295
kern.timecounter.tc.HPET.counter: 3013495652
kern.timecounter.tc.HPET.frequency: 14318180
kern.timecounter.tc.HPET.quality: 950
kern.timecounter.tc.TSC-low.mask: 4294967295
kern.timecounter.tc.TSC-low.counter: 4067509463
kern.timecounter.tc.TSC-low.frequency: 11458556
kern.timecounter.tc.TSC-low.quality: -100</pre> <p>The output nodes are defined as follows:</p>
<dl> 
<dt><var>kern.timecounter.tc.</var><var>X</var><var>.mask</var></dt> 
<dd>is a bitmask, defining valid counter bits,</dd> 
<dt><var>kern.timecounter.tc.</var><var>X</var><var>.counter</var></dt> 
<dd>is a present counter value,</dd> 
<dt><var>kern.timecounter.tc.</var><var>X</var><var>.frequency</var></dt> 
<dd>is a counter update frequency,</dd> 
<dt><var>kern.timecounter.tc.</var><var>X</var><var>.quality</var></dt> 
<dd>is an integral value, defining the quality of this time counter compared to others. A negative value means this time counter is broken and should not be used.</dd>
</dl>
<p>The time management code of the kernel automatically switches to a higher-quality time counter when it registers, unless the <var>kern.timecounter.hardware</var> sysctl has been used to choose a specific device.</p>
<p>There is no way to unregister a time counter once it has registered with the kernel. If a dynamically loaded module contains a time counter you will not be able to unload that module, even if the time counter it contains is not the one currently in use.</p> <h2>SEE ALSO</h2>
<p>attimer(4), eventtimers(4), ffclock(4), hpet(4)</p>
