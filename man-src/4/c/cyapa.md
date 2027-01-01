---
title: "cyapa(4)"
name: "cyapa"
section: "4"
letter: "c"
url: "/docs/linux/man/4-cyapa/"
description: "cyapa – Cypress APA trackpad with I2C interface driver"
---

<p><code>cyapa</code> – Cypress APA trackpad with I2C interface driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines into the kernel configuration file:</p><p>device cyapa device ig4 device iicbus</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>cyapa_load="YES"
ig4_load="YES"</code></pre><p>On many Chromebook models this driver can be automatically configured with the help of the chromebook_platform(4) driver. Alternatively, the</p><table> <tr> <td><code>cyapa</code></td> <td>driver can be manually configured in /boot/device.hints: <br/> <code>hint.cyapa.0.at=&quot;iicbus0&quot;</code> <br/> <code>hint.cyapa.0.addr=&quot;0xCE&quot;</code> <br/> <code>hint.cyapa.1.at=&quot;iicbus1&quot;</code> <br/> <code>hint.cyapa.1.addr=&quot;0xCE&quot;</code></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>cyapa</code> driver provides support for the Cypress APA trackpad. It emulates the IntelliMouse PS/2 protocol. It supports basic mouse ioctls, so that moused(8) is supported properly.</p> <h3>Trackpad layout</h3> <pre>                   2/3               1/3
          +--------------------+------------+
          |                    |   Middle   |
          |                    |   Button   |
          |       Left         |            |
          |      Button        +------------+
          |                    |   Right    |
          |                    |   Button   |
          +--------------------+............|
          |     Thumb/Button Area           | 15%
          +---------------------------------+</pre> <h3>Trackpad features</h3>
<dl> 
<dt><var>Two finger scrolling</var></dt> 
<dd>Use two fingers for Z axis scrolling.</dd> 
<dt><var>Button down/second finger</var></dt> 
<dd>While one finger clicks and holds down the touchpad, the second finger can be used to move the mouse cursor. This can be useful for drawing or selecting text.</dd> 
<dt><var>Thumb/Button area</var></dt> 
<dd>The lower 15% of the trackpad will not affect the mouse cursor position. This allows for high precision clicking, by controlling the cursor with the index finger and pushing/holding the pad down with the thumb.</dd> 
<dt><var>Trackpad button</var></dt> 
<dd>Push physical button. The left two thirds of the pad issues a LEFT button event. The upper right corner issues a MIDDLE button event. The lower right corner issues a RIGHT button. Optionally, tap to click can be enabled (see below).</dd>
</dl>
<p>On a system using device.hints(5), these values are configurable for <code>cyapa</code>:</p>
<dl> 
<dt><var>hint.cyapa.%d.at</var></dt> 
<dd>target iicbus(4).</dd> 
<dt><var>hint.cyapa.%d.addr</var></dt> 
<dd><code>cyapa</code> i2c address on the iicbus(4).</dd>
</dl> <h2>SYSCTL VARIABLES</h2>
<p>These <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) variables are available:</p>
<dl> 
<dt><var>debug.cyapa_idle_freq</var></dt> 
<dd>Scan frequency in idle mode, the default is 1.</dd> 
<dt><var>debug.cyapa_slow_freq</var></dt> 
<dd>Scan frequency in slow mode, the default is 20.</dd> 
<dt><var>debug.cyapa_norm_freq</var></dt> 
<dd>Scan frequency in normal mode, the default is 100.</dd> 
<dt><var>debug.cyapa_minpressure</var></dt> 
<dd>Minimum pressure to detect a finger, the default is 12.</dd> 
<dt><var>debug.cyapa_enable_tapclick</var></dt> 
<dd>Controls tap to click. Possible values: <dl> 
<dt>0</dt> 
<dd>Tap to click is disabled. This is the default value.</dd> 
<dt>1</dt> 
<dd>Tap to click always generates a left mouse button event.</dd> 
<dt>2</dt> 
<dd>Tap to click generates left mouse button event if the left 2/3rds of the pad are tapped and a right mouse button event otherwise.</dd> 
<dt>3</dt> 
<dd>Tap to click generates mouse button events as if the physical button was pressed (see DESCRIPTION above).</dd> </dl> </dd> 
<dt><var>debug.cyapa_tapclick_min_ticks</var></dt> 
<dd>Minimum tap duration in ticks to create a click, the default is 1.</dd> 
<dt><var>debug.cyapa_tapclick_max_ticks</var></dt> 
<dd>Maximum tap duration in ticks to create a click, the default is 8.</dd> 
<dt><var>debug.cyapa_move_min_ticks</var></dt> 
<dd>Minimum ticks before cursor movement occurs, the default is 4.</dd> 
<dt><var>debug.cyapa_scroll_wait_ticks</var></dt> 
<dd>Ticks to wait before starting to scroll, the default is 0.</dd> 
<dt><var>debug.cyapa_scroll_stick_ticks</var></dt> 
<dd>Ticks while preventing cursor movement on single finger after scroll, the default is 15.</dd> 
<dt><var>debug.cyapa_thumbarea_percent</var></dt> 
<dd>Size of bottom thumb area in percent, the default is 15.</dd> 
<dt><var>debug.cyapa_debug</var></dt> 
<dd>Setting this to a non-zero value enables debug output to console and syslog, the default is 0.</dd> 
<dt><var>debug.cyapa_reset</var></dt> 
<dd>Setting this to a non-zero value reinitializes the device. The sysctl resets to zero immediately.</dd>
</dl> <h2>FILES</h2>
<p><code>cyapa</code> creates /dev/cyapa0, which presents the mouse as an <var>IntelliMouse PS/2</var> device. It supports moused(8) levels 0 through 2, level 1 is used by default.</p> <h2>EXAMPLES</h2>
<p>To use <code>cyapa</code> with moused(8), add the following lines to the rc.conf(5) file:</p>

<p><code>moused_enable=&quot;YES&quot;</code></p>
<p><code>moused_port=&quot;/dev/cyapa0&quot;</code></p>
<p>If vertical scrolling is not desired, add</p>

<p><code>moused_flags=&quot;-l0&quot;</code></p>
<p>to rc.conf(5).</p>
<p>Enable tap to click for the left and the right mouse button and disable the thumb area by adding these lines to the <a href="/docs/linux/man/5-sysctl-conf/">sysctl.conf</a>(5) file:</p>

<p><code>debug.cyapa_thumbarea_percent=0</code></p>
<p><code>debug.cyapa_enable_tapclick=2</code></p> <h2>SEE ALSO</h2>
<p>chromebook_platform(4), ig4(4), iicbus(4), sysmouse(4), moused(8)</p> <h2>AUTHORS</h2>
<p>The original <code>cyapa</code> driver was written for DragonFly BSD by Matthew Dillon.</p>
<p>It has been ported, modified, and enhanced for FreeBSD by Michael Gmelin &lt;<a href="mailto:freebsd@grem.de">freebsd@grem.de</a>&gt;.</p>
<p>This manual page was written by Michael Gmelin &lt;<a href="mailto:freebsd@grem.de">freebsd@grem.de</a>&gt;.</p> <h2>BUGS</h2>
<p>The <code>cyapa</code> driver detects the device from the I2C address. This might have unforeseen consequences if the initialization sequence is sent to an unknown device at that address.</p>
