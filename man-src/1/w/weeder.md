---
title: "weeder(1)"
name: "weeder"
section: "1"
letter: "w"
url: "/docs/linux/man/1-weeder/"
description: "weeder – Weeder Solid State Relay Module Controller"
---

<p>weeder – Weeder Solid State Relay Module Controller</p>
 <h2>SYNOPSIS</h2>
<pre><code>weeder [options] [attenuation]</code></pre><h2>DESCRIPTION</h2>
<p>Set or get the attenuation level on the Qualcomm Atheros Production Test System using a local RS-232 communication port. Attenuator settings are changed if an attenuation value is specified. Attenuator settings are read and displayed if no attenuation value is specified. The serial port settings must be configured before running this program. Settings are 9600 baud, no parity, 8 data and 1 stop bit. See datasheet <i>http://www.weedtech.com/wtssr-m.pdf</i> for more information.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-<b>e</b><i> echo</i></dt> 
<dd>Enable or disable echo mode. The value of <b>echo</b> can be <b>1</b>=on or <b>0</b>=off. Alternately, keywords &quot;<b>on</b>&quot; and &quot;<b>off</b>&quot; can be used. Atheros recommends that you always disable echo when using this program to speed relay switching.  </dd> 
<dt>-<b>m</b><i> mode</i></dt> 
<dd>Turn on or off the Device Under Test power. The value of <b>mode</b> can be <b>1</b>=on or <b>0</b>=off. Alternately, keywords &quot;<b>on</b>&quot; and &quot;<b>off</b>&quot; can be used.  </dd> 
<dt>-<b>o</b><i> units</i></dt> 
<dd>Change relay control module order. Individual relay control modules are assigned a digital address that can be referenced using the UTF-8 letters &quot;[A-P]&quot; then &quot;[a-p]&quot;. The Atheros PTS is configured so that module &quot;B&quot; is activated before module &quot;A&quot;. This options lets you specify some other module order. The default value is &quot;BA&quot; to indicate &quot;B&quot; before &quot;A&quot;.  </dd> 
<dt>-<b>p</b><i> port</i></dt> 
<dd>The name of the serial port. On Linux, the name is usually &quot;/dev/ttyS[0-4]&quot;. On OS/X, the name is usually &quot;/dev/cua[0-4]&quot;. On Windows, the name is &quot;com[0-9]:&quot;. The default is &quot;/dev/ttyS0&quot; on Linux and &quot;com1:&quot; on Windows. If environment string &quot;<b>WEEDER</b>&quot; is defined then it takes precedence over the default serial port. This option then takes precedence over either default. Belkin USB-to-serial cables are named &quot;/dev/ttyUSB0&quot; on Linux.  </dd> 
<dt>-<b>w</b><i> wait</i></dt> 
<dd>Wait time in milliseconds. Serial I/O operation are slow and a delay is needed after each write operation. Unfortunately, different operating systems require different wait times. This options lets you adjust the time. The default is 10 milliseconds which should be adequate on most systems.  </dd>
</dl> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>attenuation</i></dt> 
<dd>The attenuation in decibels. The attenuation may be expressed in decimal, binary or hexadecimal when setting attenuator but is displayed in decimal when reading the attenuator. Binary values start with &quot;0b&quot; and hexadecimal values start with &quot;0x&quot;.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>The following example turns the Device Under Test power on and configures the attenuator for <b>72</b>db attenuation. Option <b>-m</b> is not necessary if the Device Under Test power is already on.</p>

<p> <br/> # weeder -m 1 72</p>

<p>The next example configures the controller for <b>42</b>db attenuation. There is no needed to turn the Device Under Test on again because it remains on until turned off.</p>

<p> <br/> # weeder 42</p>

<p>The next example configures the controller for <b>56</b>db attenuation and turns the Device Under Test off.</p>

<p> <br/> # weeder -m off 56</p>

<p>The next example displays the current attenuation on the console because no attenuation value was specified.</p>

<p> <br/> # weeder</p>
 <h2>REFERENCES</h2>
<p>Information shown above applies to WTSSR-M Solid State Relay Module by Weeder Technologies, 90-A Beal Pkwy NW, Fort Walton Beach FL 32548 USA; Tel +44 850 863 5723.</p>
 <h2>SEE ALSO</h2>
<p><b>amp</b>(<b>1</b>), <b>ptsctl</b>(<b>1</b>), <b>WTSSR-M</b>(<b>1</b>)</p>
 <h2>CREDITS</h2><p> Charles Maier</p>
