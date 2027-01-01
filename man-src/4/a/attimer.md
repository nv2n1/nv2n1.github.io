---
title: "attimer(4)"
name: "attimer"
section: "4"
letter: "a"
url: "/docs/linux/man/4-attimer/"
description: "attimer – i8254 Programmable Interval Timer (AT Timer) driver"
---

<p><code>attimer</code> – i8254 Programmable Interval Timer (AT Timer) driver</p> <h2>SYNOPSIS</h2>
<p>This driver is a mandatory part of x86 kernels.</p><p>The following tunables are settable from the loader(8):</p><dl> 
<dt><var>hint.attimer.</var><var>X</var><var>.clock</var></dt> 
<dd>controls support for the event timer functionality. Setting this value to <code>0</code> disables it. The default value is <code>1</code>.</dd> 
<dt><var>hint.attimer.</var><var>X</var><var>.timecounter</var></dt> 
<dd>controls support for the time counter functionality. Setting this value to <code>0</code> disables it. The default value is <code>1</code>.</dd> 
<dt><var>hw.i8254.freq</var></dt> 
<dd>allows overriding the default counter frequency. The same value is also available at run-time via the <var>machdep.i8254_freq</var> sysctl.</dd>
</dl><h2>DESCRIPTION</h2>
<p>This driver uses i8254 Programmable Interval Timer (AT Timer) hardware to supply the kernel with one timecounter and one event timer, and to generate sound tones for the system speaker. This hardware includes three channels. Each channel includes a 16 bit counter which decreases with a known, platform-dependent frequency. Counters can operate in several different modes, including periodic and one-shot. The output of each channel has platform-defined wiring: one channel is wired to the interrupt controller and may be used as event timer, one channel is wired to the speaker and used to generate sound tones, and one timer is reserved for platform purposes.</p>
<p>The <code>attimer</code> driver uses a single hardware channel to provide both time counter and event timer functionality. To make this possible, the respective counter must be running in periodic mode. As a result, the one-shot event timer mode is supported only when time counter functionality is disabled.</p>
<p>The event timer provided by the driver is irrelevant to CPU power states.</p> <h2>SEE ALSO</h2>
<p>apic(4), atrtc(4), eventtimers(4), hpet(4), timecounters(4)</p>
