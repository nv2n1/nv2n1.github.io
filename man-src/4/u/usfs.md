---
title: "usfs(4)"
name: "usfs"
section: "4"
letter: "u"
url: "/docs/linux/man/4-usfs/"
description: "usfs – USB device side support for bulk only transport mass storage"
---

<p><code>usfs</code> – USB device side support for bulk only transport mass storage</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device usb device usfs</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>usfs_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>This driver is obsolete. Users are advised to use cfumass(4) instead.</p>
<p>The <code>usfs</code> driver provides support for emulating an USB mass storage device when the USB stack is activated in USB device side mode (the usb_template(4) module is loaded and the <var>hw.usb.template</var> sysctl is set to 0).</p>
<p>Upon attach the driver creates a RAM disk which can be read and written.</p> <h2>SEE ALSO</h2>
<p>cfumass(4), umass(4), usb(4), usb_template(4)</p> <h2>HISTORY</h2>
<p>The <code>usfs</code> driver appeared in FreeBSD 8.0.</p>
