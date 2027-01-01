---
title: "eventtimers(4)"
name: "eventtimers"
section: "4"
letter: "e"
url: "/docs/linux/man/4-eventtimers/"
description: "eventtimers – kernel event timers subsystem"
---

<p><code>eventtimers</code> – kernel event timers subsystem</p> <h2>SYNOPSIS</h2>
<p>Kernel uses several types of time-related devices, such as: real time clocks, time counters and event timers. Real time clocks responsible for tracking real world time, mostly when system is down. Time counters are responsible for generation of monotonically increasing timestamps for precise uptime tracking purposes, when system is running. Event timers are responsible for generating interrupts at specified time or periodically, to run different time-based events. This page is about the last.</p><h2>DESCRIPTION</h2>
<p>Kernel uses time-based events for many different purposes: scheduling, statistics, time keeping, profiling and many other things, based on callout(9) mechanism. These purposes now grouped into three main callbacks:</p>
<dl> 
<dt><code>hardclock</code>()</dt> 
<dd>callout(9) and timekeeping events entry. Called with frequency defined by <var>hz</var> variable, usually 1000Hz.</dd> 
<dt><code>statclock</code>()</dt> 
<dd>statistics and scheduler events entry. Called with frequency about 128Hz.</dd> 
<dt><code>profclock</code>()</dt> 
<dd>profiler events entry. When enabled, called with frequency about 8KHz.</dd>
</dl>
<p>Different platforms provide different kinds of timer hardware. The goal of the event timers subsystem is to provide unified way to control that hardware, and to use it, supplying kernel with all required time-based events.</p>
<p>Each driver implementing event timers, registers them at the subsystem. It is possible to see the list of present event timers, like this, via <var>kern.eventtimer</var> sysctl:</p> <pre>kern.eventtimer.choice: HPET(550) LAPIC(400) i8254(100) RTC(0)
kern.eventtimer.et.LAPIC.flags: 15
kern.eventtimer.et.LAPIC.frequency: 0
kern.eventtimer.et.LAPIC.quality: 400
kern.eventtimer.et.i8254.flags: 1
kern.eventtimer.et.i8254.frequency: 1193182
kern.eventtimer.et.i8254.quality: 100
kern.eventtimer.et.RTC.flags: 17
kern.eventtimer.et.RTC.frequency: 32768
kern.eventtimer.et.RTC.quality: 0
kern.eventtimer.et.HPET.flags: 7
kern.eventtimer.et.HPET.frequency: 14318180
kern.eventtimer.et.HPET.quality: 550</pre> <p>where:</p>
<dl> 
<dt><var>kern.eventtimer.et.</var><var>X</var><var>.flags</var></dt> 
<dd>is a bitmask, defining event timer capabilities: <dl> 
<dt>1</dt> 
<dd>periodic mode supported,</dd> 
<dt>2</dt> 
<dd>one-shot mode supported,</dd> 
<dt>4</dt> 
<dd>timer is per-CPU,</dd> 
<dt>8</dt> 
<dd>timer may stop when CPU goes to sleep state,</dd> 
<dt>16</dt> 
<dd>timer supports only power-of-2 divisors.</dd> </dl> </dd> 
<dt><var>kern.eventtimer.et.</var><var>X</var><var>.frequency</var></dt> 
<dd>is a timer base frequency,</dd> 
<dt><var>kern.eventtimer.et.</var><var>X</var><var>.quality</var></dt> 
<dd>is an integral value, defining how good is this timer, comparing to others.</dd>
</dl>
<p>Timers management code of the kernel chooses one timer from that list. Current choice can be read and affected via <var>kern.eventtimer.timer</var> tunable/sysctl. Several other tunables/sysctls are affecting how exactly this timer is used:</p>
<dl> 
<dt><var>kern.eventtimer.periodic</var></dt> 
<dd>allows to choose periodic and one-shot operation mode. In periodic mode, periodic interrupts from timer hardware are taken as the only source of time for time events. One-shot mode instead uses currently selected time counter to precisely schedule all needed events and programs event timer to generate interrupt exactly in specified time. Default value depends of chosen timer capabilities, but one-shot mode is preferred, until other is forced by user or hardware.</dd> 
<dt><var>kern.eventtimer.singlemul</var></dt> 
<dd>in periodic mode specifies how much times higher timer frequency should be, to not strictly alias <code>hardclock</code>() and <code>statclock</code>() events. Default values are 1, 2 or 4, depending on configured HZ value.</dd> 
<dt><var>kern.eventtimer.idletick</var></dt> 
<dd>makes each CPU to receive every timer interrupt independently of whether they busy or not. By default this options is disabled. If chosen timer is per-CPU and runs in periodic mode, this option has no effect - all interrupts are always generating.</dd>
</dl> <h2>SEE ALSO</h2>
<p>apic(4), atrtc(4), attimer(4), hpet(4), timecounters(4), eventtimers(9)</p>
