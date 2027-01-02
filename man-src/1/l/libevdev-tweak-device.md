---
title: "libevdev-tweak-device(1)"
name: "libevdev-tweak-device"
section: "1"
letter: "l"
url: "/docs/linux/man/1-libevdev-tweak-device/"
description: "libevdev-tweak-device – modify an evdev kernel device"
---

<p>libevdev-tweak-device – modify an evdev kernel device</p> <h2>SYNOPSIS</h2>
<p>libevdev-tweak-device --abs ABS_X [--min a] [--max b] [--res c] [--fuzz d] [--flat e] /dev/input/eventX libevdev-tweak-device --resolution res[,yres] /dev/input/eventX</p><p>libevdev-tweak-device --led LED_NUML --on|--off /dev/input/eventX</p><h2>DESCRIPTION</h2>
<p>The <i>libevdev-tweak-device</i> tool changes the properties of the evdev kernel device at <i>/dev/input/eventX.</i> Currently this may be used to force an LED on or off, or to change the properties of an absolute axis (e.g. its minimum/maximum range or resolution). Changes are permanent until the device is removed.</p> <h2>OPTIONS</h2> <h3>Changing absolute axes</h3>
<dl> 
<dt><b>--abs axis</b></dt> 
<dd>Change the given named ABS_ kernel axis, e.g. ABS_X. For a full list, see linux/input.h. Each of the options <b>min, max, res, fuzz, flat</b> may be given.</dd> 
<dt><b>--min v</b></dt> 
<dd>Set the absinfo minimum to the value v</dd> 
<dt><b>--max v</b></dt> 
<dd>Set the absinfo maximum to the value v</dd> 
<dt><b>--res v</b></dt> 
<dd>Set the absinfo resolution to the value v</dd> 
<dt><b>--fuzz v</b></dt> 
<dd>Set the absinfo fuzz to the value v</dd> 
<dt><b>--flat v</b></dt> 
<dd>Set the absinfo flat to the value v</dd>
</dl> <h3>Changing the x/y resolution</h3>
<dl> 
<dt><b>--resolution res[,yres]</b></dt> 
<dd>Changes the resolution of the ABS_X, ABS_MT_POSITION_X, ABS_Y, and ABS_MT_POSITION_Y axis to the given resolution. If only one resolution value is provided, both x and y axis are set to the same resolution, otherwise the first resolution value is applied to the x axes and the second value to the y axes.</dd>
</dl> <h3>Toggling LEDs</h3>
<dl> 
<dt><b>--led led</b></dt> 
<dd>Change the given LED, e.g. LED_NUML. For a full list, see linux/input.h.</dd> 
<dt><b>--on</b></dt> 
<dd>Change the LED state to on</dd> 
<dt><b>--off</b></dt> 
<dd>Change the LED state to off</dd>
</dl> <h2>NOTES</h2>
<p>The kernel does not notify processes about absinfo property changes. Any process that has previously obtained the absinfo from the device will remain on the old information. This makes using this tool potentially racy, use with caution.</p>
