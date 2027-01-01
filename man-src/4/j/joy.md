---
title: "joy(4)"
name: "joy"
section: "4"
letter: "j"
url: "/docs/linux/man/4-joy/"
description: "joy – joystick device driver"
---

<p><code>joy</code> – joystick device driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device joy</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>joy_load="YES"</code></pre><p>In /boot/device.hints: hint.joy.0.at="isa" hint.joy.0.port="0x201" hint.joy.1.at="isa" hint.joy.1.port="0x201"</p><pre><code>#include &lt;sys/joystick.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The joystick device driver allows applications to read the status of the PC joystick.</p>
<p>This device may be opened by only one process at a time.</p>
<p>The joystick status is read from a structure via a read() call. The structure is defined in the header file as follows:</p> <pre>	struct joystick {
		int x;         /* x position */
		int y;         /* y position */
		int b1;	       /* button 1 status */
		int b2;	       /* button 2 status */
	};</pre> <p>Positions are typically in the range 0-2000.</p> <h3>One line perl example:</h3> <pre>perl -e 'open(JOY,&quot;/dev/joy0&quot;)||die;while(1)
{sysread(JOY,$x,16);@j=unpack(&quot;iiii&quot;,$x);print &quot;@j\n&quot;;sleep(1);}'</pre> <h3>ioctl calls</h3>
<p>Several ioctl() calls are also available. They take an argument of type int *</p>
<dl> 
<dt><code>JOY_SETTIMEOUT</code> <var>int *limit</var></dt> 
<dd>Set the time limit (in microseconds) for reading the joystick status. Setting a value too small may prevent to get correct values for the positions (which are then set to -2147483648), however this can be useful if one is only interested by the buttons status.</dd> 
<dt><code>JOY_GETTIMEOUT</code> <var>int *limit</var></dt> 
<dd>Get the time limit (in microseconds) used for reading the joystick status.</dd> 
<dt><code>JOY_SET_X_OFFSET</code> <var>int *offset</var></dt> 
<dd>Set the value to be added to the X position when reading the joystick status.</dd> 
<dt><code>JOY_SET_Y_OFFSET</code> <var>int *offset</var></dt> 
<dd>Set the value to be added to the Y position when reading the joystick status.</dd> 
<dt><code>JOY_GET_X_OFFSET</code> <var>int *offset</var></dt> 
<dd>Get the value which is added to the X position when reading the joystick status.</dd> 
<dt><code>JOY_GET_Y_OFFSET</code> <var>int *offset</var></dt> 
<dd>Get the value which is added to the Y position when reading the joystick status.</dd>
</dl> <h2>TECHNICAL SPECIFICATIONS</h2>
<p>The pinout of the DB-15 connector is as follow:</p> <pre>  1  XY1 (+5v)
  2  Switch 1
  3  X1 (potentiometer #1)
  4  Switch 1 (GND)
  5  Switch 2 (GND)
  6  Y1 (potentiometer #2)
  7  Switch 2
  8  N.C.
  9  XY2 (+5v)
 10  Switch 4
 11  X2 (potentiometer #3)
 12  Switch 3&amp;4 (GND)
 13  Y2 (potentiometer #4)
 14  Switch 3
 15  N.C.</pre> <p>Pots are normally 0-150k variable resistors (0-100k sometimes), and according to the IBM technical reference, the time is given by Time = 24.2e-6s + 0.011e-6s * R/Ohms</p> <h2>FILES</h2>
<dl> 
<dt>/dev/joy?</dt> 
<dd>joystick device files</dd>
</dl> <h2>HISTORY</h2>
<p>The <code>joy</code> driver appeared in FreeBSD 2.0.5.</p> <h2>AUTHORS</h2>
<p>Jean-Marc Zucconi &lt;<a href="mailto:jmz@cabri.obs-besancon.fr">jmz@cabri.obs-besancon.fr</a>&gt;</p>
