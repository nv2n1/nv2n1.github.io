---
title: "hal_input(1)"
name: "hal_input"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hal_input/"
description: "hal_input – control HAL pins with any Linux input device, including USB HID devices"
---

<p>hal_input – control HAL pins with any Linux input device, including USB HID devices</p> <h2>SYNOPSIS</h2>
<pre><code>loadusr hal_input [-KRAL] inputspec ...</code></pre><h2>DESCRIPTION</h2>
<p>hal_input is an interface between HAL and any Linux input device, including USB HID devices. For each device named, <b>hal_input</b> creates pins corresponding to its keys, absolute axes, and LEDs. At a fixed rate of approximately 10ms, it synchronizes the device and the HAL pins.</p> <h2>INPUT SPECIFICATION</h2>
<p>The <i>inputspec</i> may be in one of several forms:</p>
<dl> 
<dt>A string <i>S</i></dt> 
<dd>A substring or shell-style pattern match will be tested against the &quot;name&quot; of the device, the &quot;phys&quot; (which gives information about how it is connected), and the &quot;id&quot;, which is a string of the form &quot;Bus=... Vendor=... Product=... Version=...&quot;. You can view the name, phys, and id of attached devices by executing <b>less /proc/bus/input/devices</b>. Examples:</dd>
</dl>
<p>SpaceBall</p><p>&quot;Vendor=001f Product=0001&quot;</p>
<p>serio*/input0</p> <dl> 
<dt>A number <i>N</i></dt> 
<dd>This opens <b>/dev/input/event</b><i>N</i>. Except for devices that are always attached to the system, this number may change over reboots or when the device is removed. For this reason, using an integer is not recommended.</dd>
</dl>
<p>When several devices are identified by the same string, add &quot;<b>:</b><i>N</i>&quot; where <i>N</i> is the index of the desired device. For example, if <b>Mouse</b> matches <b>input3</b> and <b>input10</b>, then <b>Mouse</b> and <b>Mouse:0</b> select <b>input3</b>. Specifying <b>mouse:1</b> selects input10.</p>
<p>For devices that appear as multiple entries in /dev/input, these indices are likely to stay the same every time. For multiple identical devices, these indices are likely to depend on the insertion order, but stay the same across reboots as long as the devices are not moved to different ports or unplugged while the machine is booted.</p>
<p>If the first character of the <i>inputspec</i> is a &quot;+&quot;, then <b>hal_input</b> requests exclusive access to the device. The first device matching an <i>inputspec</i> is used. Any number of <i>inputspec</i>s may be used.</p>
<p>A <i>subset option</i><i> may precede each </i><i>inputspec</i>. The subset option begins with a dash. Each letter in the subset option specifies a device feature to <b>include</b>. Features that are not specified are excluded. For instance, to export keyboard LEDs to HAL without exporting keys, use</p>
<p>hal_input -L <i>keyboard</i> ...</p>
 <h2>DEVICE FEATURES SUPPORTED</h2>
<ul> <li>EV_KEY (buttons and keys). Subset -K</li> <li>EV_ABS (absolute analog inputs). Subset -A</li> <li>EV_REL (relative analog inputs). Subset -R</li> <li>EV_LED (LED outputs). Subset -L</li>
</ul> <h2>HAL PINS AND PARAMETERS</h2> <h3>For buttons</h3>
<dl> 
<dt><b>input.<i>N</i><b>.btn-</b><i>name</i> bit out</b></dt> 
<dd></dd> 
<dt><b>input.<i>N</i><b>.btn-</b><i>name</i><b>-not</b> bit out</b></dt> 
<dd>Created for each button on the device.</dd>
</dl> <h3>For keys</h3>
<dl> 
<dt><b>input.<i>N</i><b>.key-</b><i>name</i><b></b></b></dt> 
<dd></dd> 
<dt><b>input.<i>N</i><b>.key-</b><i>name</i><b>-not</b></b></dt> 
<dd>Created for each key on the device.</dd>
</dl> <h3>For absolute axes</h3>
<dl> 
<dt><b>input.<i>N</i><b>.abs-</b><i>name</i><b>-counts</b> s32 out</b></dt> 
<dd></dd> 
<dt><b>input.<i>N</i><b>.abs-</b><i>name</i><b>-position</b> float out</b></dt> 
<dd></dd> 
<dt><b>input.<i>N</i><b>.abs-</b><i>name</i><b>-scale</b> parameter float rw</b></dt> 
<dd></dd> 
<dt><b>input.<i>N</i><b>.abs-</b><i>name</i><b>-offset</b> parameter float rw</b></dt> 
<dd></dd> 
<dt><b>input.<i>N</i><b>.abs-</b><i>name</i><b>-fuzz</b> parameter s32 rw</b></dt> 
<dd></dd> 
<dt><b>input.<i>N</i><b>.abs-</b><i>name</i><b>-flat</b> parameter s32 rw</b></dt> 
<dd></dd> 
<dt><b>input.<i>N</i><b>.abs-</b><i>name</i><b>-min</b> parameter s32 r</b></dt> 
<dd></dd> 
<dt><b>input.<i>N</i><b>.abs-</b><i>name</i><b>-max</b> parameter s32 r</b></dt> 
<dd>Created for each absolute axis on the device. Device positions closer than <b>flat</b> to <b>offset</b> are reported as <b>offset</b> in <b>counts</b>, and <b>counts</b> does not change until the device position changes by at least <b>fuzz</b>. The position is computed as <b>position</b> = (<b>counts</b> - <b>offset</b>) / <b>scale</b>. The default value of <b>scale</b> and <b>offset</b> map the range of the axis reported by the operating system to [-1,1]. The default values of <b>fuzz</b> and <b>flat</b> are those reported by the operating system. The values of <b>min</b> and <b>max</b> are those reported by the operating system.</dd>
</dl> <h3>For relative axes</h3>
<dl> 
<dt><b>input.<i>N</i><b>.rel-</b><i>name</i><b>-counts</b> s32 out</b></dt> 
<dd></dd> 
<dt><b>input.<i>N</i><b>.rel-</b><i>name</i><b>-position</b> float out</b></dt> 
<dd></dd> 
<dt><b>input.<i>N</i><b>.rel-</b><i>name</i><b>-reset</b> bit in</b></dt> 
<dd></dd> 
<dt><b>input.<i>N</i><b>.rel-</b><i>name</i><b>-scale</b> parameter float rw</b></dt> 
<dd></dd> 
<dt><b>input.<i>N</i><b>.rel-</b><i>name</i><b>-absolute</b> parameter s32 rw</b></dt> 
<dd></dd> 
<dt><b>input.<i>N</i><b>.rel-</b><i>name</i><b>-precision</b> parameter s32 rw</b></dt> 
<dd></dd> 
<dt><b>input.<i>N</i><b>.rel-</b><i>name</i><b>-last</b> parameter s32 rw</b></dt> 
<dd>Created for each relative axis on the device. As long as <b>reset</b> is true, <b>counts</b> is reset to zero regardless of any past or current axis movement. Otherwise, <b>counts</b> increases or decreases according to the motion of the axis. <b>counts</b> is divided by position-scale to give <b>position</b>. The default value of <b>position</b> is 1. There are some devices, notably scroll wheels, which return signed values with less resolution than 32 bits. The default value of <b>precision</b> is 32. <b>precision</b> can be set to 8 for a device that returns signed 8 bit values, or any other value from 1 to 32. <b>absolute</b>, when set true, ignores duplicate events with the same value. This allows for devices that repeat events without any user action to work correctly. <b>last</b> shows the most recent count value returned by the device, and is used in the implementation of <b>absolute</b>.</dd>
</dl> <h3>For LEDs</h3>
<dl> 
<dt><b>input.<i>N</i><b>.led-</b><i>name</i> bit out</b></dt> 
<dd></dd> 
<dt><b>input.<i>N</i><b>.led-</b><i>name</i><b>-invert</b> parameter bit rw</b></dt> 
<dd>Created for each LED on the device.</dd>
</dl> <h2>PERMISSIONS AND UDEV</h2>
<p>By default, the input devices may not be accessible to regular users--<b>hal_input</b> requires read-write access, even if the device has no outputs.</p>
<p>Different versions of udev have slightly different, incompatible syntaxes. For this reason, it is not possible for this manual page to give an accurate example. The <b><a href="/docs/linux/man/7-udev/">udev</a>(7)</b> manual page documents the syntax used on your Linux distribution. To view it in a terminal, the command is <b>man 7 udev</b>.</p>
 <h2>BUGS</h2>
<p>The initial state of keys, buttons, and absolute axes are erroneously reported as FALSE or 0 until an event is received for that key, button, or axis.</p> <h2>SEE ALSO</h2>
<p><b>udev(8)</b>, <b><a href="/docs/linux/man/7-udev/">udev</a>(7)</b></p>
