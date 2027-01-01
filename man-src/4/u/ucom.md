---
title: "ucom(4)"
name: "ucom"
section: "4"
letter: "u"
url: "/docs/linux/man/4-ucom/"
description: "ucom – USB tty support"
---

<p><code>ucom</code> – USB tty support</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following line in your kernel configuration file:</p><p>device ucom</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>ucom_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>ucom</code> driver attaches to USB modems, serial ports, and other devices that need to look like a tty. The <code>ucom</code> driver shows a behavior like a <a href="/docs/linux/man/4-tty/">tty</a>(4). This means that normal programs such as tip(1) or ppp(8) can be used to access the device.</p> <h2>SYSCTL VARIABLES</h2>
<p>The following variables are available as both <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) variables and loader(8) tunables:</p>
<dl> 
<dt><var>hw.usb.ucom.debug</var></dt> 
<dd>Debug output level, where 0 is debugging disabled and larger values increase debug message verbosity. Default is 0.</dd> 
<dt><var>hw.usb.ucom.device_mode_console</var></dt> 
<dd>When set to 1, the <code>ucom</code> driver will mark terminals as console devices when operating in device mode. Default is 1.</dd> 
<dt><var>hw.usb.ucom.pps_mode</var></dt> 
<dd>Enables and configure PPS capture mode as described below.</dd>
</dl> <h2>Pulse Per Second (PPS) Timing Interface</h2>
<p>The <code>ucom</code> driver can capture PPS timing information as defined in RFC 2783. The API, accessed via <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2), is available on the tty device. To use the PPS capture feature with <a href="/docs/linux/man/8-ntpd/">ntpd</a>(8), symlink the tty device to <var>/dev/pps0.</var></p>
<p>The <var>hw.usb.ucom.pps_mode</var> sysctl configures the PPS capture mode. It can be set in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5) or <a href="/docs/linux/man/5-sysctl-conf/">sysctl.conf</a>(5). The following capture modes are available:</p> <dl> 
<dt>0</dt> 
<dd>Capture disabled (default).</dd> 
<dt>1</dt> 
<dd>Capture pulses on the CTS line.</dd> 
<dt>2</dt> 
<dd>Capture pulses on the DCD line.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>/dev/ttyU*</dt> 
<dd>for callin ports</dd> 
<dt>/dev/ttyU*.init</dt> <dd style="width: auto;"> </dd> 
<dt>/dev/ttyU*.lock</dt> 
<dd>corresponding callin initial-state and lock-state devices  </dd> 
<dt>/dev/cuaU*</dt> 
<dd>for callout ports</dd> 
<dt>/dev/cuaU*.init</dt> <dd style="width: auto;"> </dd> 
<dt>/dev/cuaU*.lock</dt> 
<dd>corresponding callout initial-state and lock-state devices</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/4-tty/">tty</a>(4), uark(4), ubsa(4), ubser(4), uchcom(4), ucycom(4), ufoma(4), uftdi(4), uhso(4), uipaq(4), umcs(4), umct(4), umodem(4), umoscom(4), uplcom(4), usb(4), uslcom(4), uvisor(4), uvscom(4)</p> <h2>HISTORY</h2>
<p>The <code>ucom</code> driver was adopted from NetBSD in March of 2002. This manual page was adopted from NetBSD by Tom Rhodes &lt;<a href="mailto:trhodes@FreeBSD.org">trhodes@FreeBSD.org</a>&gt; in April 2002.</p> <h2>BUGS</h2>
<p>Prior to FreeBSD 6.0 <code>ucom</code> created /dev/ucom? rather than the uniform device names created today. Old scripts must be adjusted accordingly.</p>
