---
title: "ubtbcmfw(4)"
name: "ubtbcmfw"
section: "4"
letter: "u"
url: "/docs/linux/man/4-ubtbcmfw/"
description: "ubtbcmfw – Firmware driver for Broadcom BCM2033 chip based Bluetooth USB devices"
---

<p><code>ubtbcmfw</code> – Firmware driver for Broadcom BCM2033 chip based Bluetooth USB devices</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following line in your kernel configuration file:</p><p>device ubtbcmfw</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>ubtbcmfw_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>ubtbcmfw</code> is a firmware driver for Broadcom BCM2033 chip based Bluetooth USB devices. It provides minimal access to the parts of the device required to download firmware.</p>
<p>The <code>ubtbcmfw</code> driver creates three fixed endpoint device nodes.</p>
<p>The control transfers can only happen on the control endpoint which is always endpoint 0. Control requests are issued by <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) calls.</p>
<p>Only incoming transfers are supported on an interrupt endpoint. To perform I/O on an interrupt endpoint, <a href="/docs/linux/man/2-read/">read</a>(2) should be used. All I/O operations on an interrupt endpoint are unbuffered. Interrupt endpoint is always endpoint 1.</p>
<p>Only outgoing bulk transfers are supported on a bulk endpoint. To perform I/O on a bulk endpoint, <a href="/docs/linux/man/2-write/">write</a>(2) should be used. All I/O operations on a bulk endpoint are unbuffered. Outgoing bulk endpoint is always endpoint 2.</p>
<p>The control endpoint (endpoint 0) handles the following <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) calls:</p>
<dl> 
<dt><code>USB_GET_DEVICE_DESC</code> (<var>usb_device_descriptor_t</var>)</dt> 
<dd>Return the device descriptor.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>/dev/ubtbcmfw<var>N</var>.<var>EE</var></dt> 
<dd>Endpoint <var>EE</var> of device <var>N</var>.</dd>
</dl> <h2>SEE ALSO</h2>
<p>ng_ubt(4), ugen(4), usb(4), bcmfw(8)</p> <h2>HISTORY</h2>
<p>The <code>ubtbcmfw</code> driver was implemented in FreeBSD 5.0.</p> <h2>AUTHORS</h2>
<p>Maksim Yevmenkin &lt;<a href="mailto:m_evmenkin@yahoo.com">m_evmenkin@yahoo.com</a>&gt;</p> <h2>BUGS</h2>
<p>Most likely. Please report if found.</p>
