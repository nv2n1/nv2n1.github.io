---
title: "ptsctl(1)"
name: "ptsctl"
section: "1"
letter: "p"
url: "/docs/linux/man/1-ptsctl/"
description: "ptsctl – PTS Module Controller"
---

<p>ptsctl – PTS Module Controller</p>
 <h2>SYNOPSIS</h2>
<pre><code>ptsctl [options]</code></pre><h2>DESCRIPTION</h2>
<p>Set attenuation level on the Qualcomm Atheros Production Test System using a local RS-232 communication port. The port settings must be configured before running this program. Settings are 9600 baud, no parity, 8 data and 1 stop bit. See datasheet <i>http://www.weedtech.com/wtssr-m.pdf</i> for more information.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-<b>f</b><i> file</i></dt> 
<dd>The name of the serial port. On Linux, the name is usually &quot;/dev/ttyS[0-4]&quot;. On OS/X, the name is usually &quot;/dev/cua[0-4]&quot;. On Windows, the name is &quot;com[0-9]:&quot;. The default is &quot;/dev/ttyS0&quot; on Linux and &quot;com1:&quot; on Windows. If environment string &quot;<b>PTSCTL</b>&quot; is defined then it takes precedence over the default serial port. This option then takes precedence over either default.  </dd> 
<dt>-<b>g</b><i> attenuation</i></dt> 
<dd>The desired line/ground attenation in Decibels. The value may be expressed in decimal, binary, or hexadecimal. Binary varues start with &quot;<b>0b</b>&quot; and hexadecimal values start with &quot;<b>0x</b>&quot;. The default for this option is <b>127</b> dB.  </dd> 
<dt>-<b>n</b><i> attenuation</i></dt> 
<dd>The desired line/neutral attenation in Decibels. The value may be expressed in decimal, binary, or hexadecimal. Binary varues start with &quot;0b&quot; and hexadecimal values start with &quot;0x&quot;. The default for this option is <b>127</b> dB.  </dd> 
<dt>-<b>p</b><i> power</i></dt> 
<dd>Turn on or off the Device Under Test power. The value of <b>power</b> can be <b>1</b>=on or <b>0</b>=off. Alternately, keywords &quot;<b>on</b>&quot; and &quot;<b>off</b>&quot; can be used.  </dd> 
<dt>-<b>r</b></dt> 
<dd>Read and display undecorated attenuator settings on stdout. Setting appear as two decimal integers representing the attenuation in decibels. The line/neutral setting appears first then the line/ground setting. This option is independent of options <b>-n</b> and <b>-g</b>. If this option is present and the other are missing then settings are display but not changed. If this setting appears with either or both of the other two then the settings are changed then read and displayed.  </dd> 
<dt>-<b>w</b><i> wait</i></dt> 
<dd>Wait time in milliseconds. Serial I/O operation are slow and a delay is needed after each write operation. Unfortunately, different operating systems require different wait times. This options lets you adjust the time. The default is 10 milliseconds which should be adequate on most systems.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>The following example turns the Device Under Test power on and configures the line/neutral attenuator for <b>72</b>dB attenuation. Line ground attenation is automatically set to <b>127</b> dB since it is not specified on the command line. Option <b>-p</b> is not necessary if the Device Under Test power is already on.</p>

<p> <br/> # ptsctl -p 1 -n 72</p>

<p>The next example configures the controller for <b>42</b> dB attenuation on line/neutral and <b>100</b> dB on line/ground. There is no needed to turn the Device Under Test on again because it remains on until turned off.</p>

<p> <br/> # ptsctl -n 42 -g 100</p>

<p>The next example configures the controller for <b>56</b> dB attenuation on line/ground and <b>127</b> dB on line/neutral, and turns the Device Under Test off.</p>

<p> <br/> # ptsctl -p off -g 56</p>

<p>The next example reads the atteuator setting and displays them on decimal format on stdout. The line/neutral setting appears first then the line/ground setting. In this example, line/neutral has <b>55</b> dB attenuation and line/ground has <b>120</b> dB attenuation.</p>

<p> <br/> # ptsctl -r <br/> 55 120</p>

<p>You can also set the attenuation and read it back using one command. The next example sets line/neutral attenuation to <b>10</b> db and line/ground attenuation to <b>50</b> db then reads the attenuator settings and displays them in the standard order, line/neutral then line/ground.</p>

<p> <br/> # ptsctl -g 50 -r -n 10 <br/> 10 50</p>
 <h2>REFERENCES</h2>
<p>Information shown above applies to WTSSR-M Solid State Relay Module by Weeder Technologies, 90-A Beal Pkwy NW, Fort Walton Beach FL 32548 USA; Tel +44 850 863 5723.</p>
 <h2>SEE ALSO</h2>
<p><b>plc</b>(<b>1</b>), <b>WTSSR-M</b>(<b>1</b>), <b>weeder</b>(<b>1</b>)</p>
 <h2>CREDITS</h2><p> Charles Maier <br/> Nathaniel Houghton</p>
