---
title: "uled(4)"
name: "uled"
section: "4"
letter: "u"
url: "/docs/linux/man/4-uled/"
description: "uled – USB LED driver"
---

<p><code>uled</code> – USB LED driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines into your kernel configuration file:</p><p>device uled device usb</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>uled_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>uled</code> driver provides support for Dream Cheeky WebMail Notifier and ThingM blink(1) notification LED.</p>
<p>Subsequently, the /dev/uled0 device can be used by userland applications.</p> <h2>IOCTLS</h2>
<p>The following <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) commands can be performed on /dev/uled0, which are defined in <code>&lt;dev/usb/uled_ioctl.h&gt;</code>:</p>
<dl> 
<dt><code>ULED_GET_COLOR</code></dt> 
<dd>The command returns LED colors with values for RGB. This <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) takes the following structure: <pre>struct uled_color {
	uint8_t	red;
	uint8_t	green;
	uint8_t	blue;
};</pre> </dd> 
<dt><code>ULED_SET_COLOR</code></dt> 
<dd>The command sets LED colors with values for RGB. It uses the same structure as above.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>/dev/uled0</dt> 
<dd>blocking device node</dd>
</dl> <h2>SEE ALSO</h2>
<p>ohci(4), uhci(4), usb(4)</p> <h2>AUTHORS</h2>
<p>The <code>uled</code> driver was written by Kevin Lo &lt;<a href="mailto:kevlo@FreeBSD.org">kevlo@FreeBSD.org</a>&gt;.</p>
