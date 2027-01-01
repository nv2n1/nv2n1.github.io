---
title: "uhso(4)"
name: "uhso"
section: "4"
letter: "u"
url: "/docs/linux/man/4-uhso/"
description: "uhso – support for several HSxPA devices from Option N.V."
---

<p><code>uhso</code> – support for several HSxPA devices from Option N.V.</p> <h2>SYNOPSIS</h2>
<p>The module can be loaded at boot time by placing the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>uhso_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>uhso</code> driver provides support for several HSxPA devices from Option N.V. that are based on their packet interface. Each device has a set of serial ports and a raw IP packet interface. The serial ports of the device are accessed through the ucom(4) driver which makes them behave like <a href="/docs/linux/man/4-tty/">tty</a>(4) devices. The packet interface is exposed as a network interface.</p>
<p>Establishing a connection on the packet interface is achieved by using the proprietary AT commands “<code>AT_OWANCALL</code>” and “<code>AT_OWANDATA</code>” on any of the available serial ports.</p>
<p>The network interface must be configured manually using the data obtain from these calls.</p>
<p>Each device usually have at least two or more serial ports, their individual purpose can be identified through <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8). Ports identified as “Modem” features a normal modem interface that can be used with PPP. Ports identified as “Diagnostic” uses a proprietary binary interface used for firmware upgrades, this port does not have a AT command interface and can not be used to control the device. Other ports features an AT command interface that can be used for normal device control.</p> <h2>HARDWARE</h2>
<p>The <code>uhso</code> driver should work with most devices from Option. The following devices have been verified to work</p>

<ul> <li>Option GlobeSurfer iCON 7.2 (new firmware)</li> <li>Option GlobeTrotter Max 7.2 (new firmware)</li> <li>Option iCON 225</li> <li>Option iCON 452</li> <li>Option iCON 505</li>
</ul>
<p>The device features a mass storage device referred to as “Zero-CD” which contains drivers for Microsoft Windows; this is the default mode for the device. The <code>uhso</code> driver automatically switches the device from “Zero-CD” mode to modem mode. This behavior can be disabled by setting <var>hw.usb.uhso.auto_switch</var> to 0 using <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8).</p> <h2>FILES</h2>
<dl> 
<dt>/dev/cuaU?.?</dt> <dd style="width: auto;"> </dd>
</dl> <h2>EXAMPLES</h2>
<p>Establishing a packet interface connection using the AT command interface available at one of the serial ports</p> <pre>AT+CGDCONT=1,,&quot;apn.provider&quot;
AT_OWANCALL=1,1,1
OK
_OWANCALL=1,1

AT_OWANDATA=1
_OWANDATA: 1, 10.11.12.13, 0.0.0.0, 10.2.3.4, 10.2.3.5, \
	0.0.0.0, 0.0.0.0, 72000</pre> <p>Configuring the interface</p> <pre>ifconfig uhso0 10.11.12.13 up
route add default -interface uhso0
echo &quot;nameserver 10.2.3.4&quot; &gt; /etc/resolv.conf
echo &quot;nameserver 10.2.3.5&quot; &gt;&gt; /etc/resolv.conf</pre> <p>The connection can be terminated with</p> <pre>AT_OWANCALL=1,0,1</pre> <h2>SEE ALSO</h2>
<p>uhsoctl(1), ucom(4), usb(4)</p> <h2>AUTHORS</h2>
<p>The <code>uhso</code> driver was written by Fredrik Lindberg &lt;<a href="mailto:fli@shapeshifter.se">fli@shapeshifter.se</a>&gt;.</p>
