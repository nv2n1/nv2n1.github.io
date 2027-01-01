---
title: "evdev-joystick(1)"
name: "evdev-joystick"
section: "1"
letter: "e"
url: "/docs/linux/man/1-evdev-joystick/"
description: "evdev-joystick – joystick calibration program"
---

<p>evdev-joystick – joystick calibration program</p> <h2>SYNOPSIS</h2>
<pre><code>evdev-joystick --help
evdev-joystick --listdevs
evdev-joystick --showcal &lt;device‐path&gt;
evdev-joystick --evdev device‐path&gt; [--axis &lt;axis&gt;] [--minimum &lt;value&gt;] [--maximum &lt;value&gt;] [--deadzone &lt;value&gt;] [--fuzz &lt;value&gt;]</code></pre><h2>DESCRIPTION</h2>
<p><b>evdev-joystick</b> calibrates joysticks. Calibrating a joystick ensures the positions on the various axes are correctly interpreted.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--h</b>, <b>--help</b></dt> 
<dd>Print out a summary of available options.</dd> 
<dt><b>--l</b>, <b>--listdevs</b></dt> 
<dd>List all joystick devices found.</dd> 
<dt><b>--s</b>, <b>--showcal</b> &lt;<b><i>device‐path</i></b>&gt;</dt> 
<dd>Show the current calibration for the specified <i>device</i>.</dd> 
<dt><b>--e</b>, <b>--evdev</b> &lt;<b><i>device‐path</i></b>&gt;</dt> 
<dd>Specify the joystick <i>device</i> to modify.</dd> 
<dt><b>--a</b>, <b>--axis</b> &lt;<b><i>axis</i></b>&gt;</dt> 
<dd>Specify the <i>axis</i> to modify (by default, all axes are calibrated).</dd> 
<dt><b>--m</b>, <b>--minimum</b> &lt;<b><i>value</i></b>&gt;</dt> 
<dd>Change the minimum for the current joystick.</dd> 
<dt><b>--M</b>, <b>--maximum</b> &lt;<b><i>value</i></b>&gt;</dt> 
<dd>Change the maximum for the current joystick.</dd> 
<dt><b>--d</b>, <b>--deadzone</b> &lt;<b><i>value</i></b>&gt;</dt> 
<dd>Change the deadzone for the current joystick.</dd> 
<dt><b>--f</b>, <b>--fuzz</b> &lt;<b><i>value</i></b>&gt;</dt> 
<dd>Change the fuzz for the current joystick.</dd>
</dl> <h2>CALIBRATION</h2>
<p>Using the Linux input system, joysticks are expected to produce values between -32767 and 32767 for axes, with 0 meaning the joystick is centred. Thus, full‐left should produce -32767 on the X axis, full‐right 32767 on the X axis, full‐forward -32767 on the Y axis, and so on.</p>
<p>Many joysticks and gamepads (especially older ones) are slightly mis‐aligned; as a result they may not use the full range of values (for the extremes of the axes), or more annoyingly they may not give 0 when centred. Calibrating a joystick provides the kernel with information on a joystick's real behaviour, which allows the kernel to correct various joysticks' deficiencies and produce consistent output as far as joystick‐using software is concerned.</p>
<p><b><a href="/docs/linux/man/1-jstest/">jstest</a></b>(1) is useful to determine whether a joystick is calibrated: when run, it should produce all 0s when the joystick is at rest, and each axis should be able to produce the values -32767 and 32767. Analog joysticks should produce values in between 0 and the extremes, but this is not necessary; digital directional pads work fine with only the three values.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ffset/">ffset</a></b>(1), <b><a href="/docs/linux/man/1-jstest/">jstest</a></b>(1).</p> <h2>AUTHORS</h2>
<p><b>evdev-joystick</b> was written by Stephen Anthony, based on VDrift's G25manage tool.</p>
<p>This manual page was written by Stephen Kitt &lt;steve@sk2.org&gt;.</p>
