---
title: "atrtc(4)"
name: "atrtc"
section: "4"
letter: "a"
url: "/docs/linux/man/4-atrtc/"
description: "atrtc – AT Real-Time Clock (RTC) driver"
---

<p><code>atrtc</code> – AT Real-Time Clock (RTC) driver</p> <h2>SYNOPSIS</h2>
<p>This driver is a mandatory part of i386/amd64 kernels.</p><p>The following tunables are settable from the loader(8):</p><dl> 
<dt><var>hint.atrtc.</var><var>X</var><var>.clock</var></dt> 
<dd>controls event timers functionality support. Setting to 0, disables it. Default value is 1.</dd> 
<dt><var>hw.atrtc.enable</var></dt> 
<dd>Forces enabling or disabling of the device(s). Setting to 0 disables it, setting to 1 enables it, bypassing any platform configuration hints. Default value is -1 (autodetect).</dd>
</dl><h2>DESCRIPTION</h2>
<p>This driver uses RTC hardware to supply kernel with time-of-day clock with 1 second resolution and one event timer. This hardware uses base frequency of 32768Hz for advancing time-of-day clock and generating periodic interrupts. Interrupts could be generated with fixed number of frequencies, from 2Hz to 8192Hz, obtained by dividing base frequency by one of supported power-of-2 divisors.</p>
<p>Event timer provided by the driver is irrelevant to CPU power states.</p> <h2>SEE ALSO</h2>
<p>apic(4), attimer(4), eventtimers(4), hpet(4)</p>
