---
title: "usb(4)"
name: "usb"
section: "4"
letter: "u"
url: "/docs/linux/man/4-usb/"
description: "usb – Universal Serial Bus"
---

<p><code>usb</code> – Universal Serial Bus</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following line in your kernel configuration file:</p><p>device usb</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>usb_load="YES"</code></pre><h2>USERLAND PROGRAMMING</h2>
<p>USB functions can be accessed from userland through the libusb library. See libusb(3) for more information.</p> <h2>DESCRIPTION</h2>
<p>FreeBSD provides machine-independent bus support and drivers for USB devices in host and device side mode.</p>
<p>The <code>usb</code> driver has three layers:</p> <dl> 
<dt>USB Controller (Bus)</dt> <dd style="width: auto;"> </dd> 
<dt>USB Device</dt> <dd style="width: auto;"> </dd> 
<dt>USB Driver</dt> <dd style="width: auto;"> </dd>
</dl> <p>The controller attaches to a physical bus like pci(4). The USB bus attaches to the controller, and the root hub attaches to the controller. Any devices attached to the bus will attach to the root hub or another hub attached to the USB bus.</p>
<p>The <code>uhub</code> device will always be present as it is needed for the root hub.</p> <h2>INTRODUCTION TO USB</h2>
<p>The USB is a system where external devices can be connected to a PC. The most common USB speeds are:</p> <dl> 
<dt>Low Speed (1.5MBit/sec)</dt> <dd style="width: auto;"> </dd> 
<dt>Full Speed (12MBit/sec)</dt> <dd style="width: auto;"> </dd> 
<dt>High Speed (480MBit/sec)</dt> <dd style="width: auto;"> </dd>
</dl> <p>Each USB has a USB controller that is the master of the bus. The physical communication is simplex which means the host controller only communicates with one USB device at a time.</p>
<p>There can be up to 127 devices connected to an USB HUB tree. The addresses are assigned dynamically by the host when each device is attached to the bus.</p>
<p>Within each device there can be up to 16 endpoints. Each endpoint is individually addressed and the addresses are static. Each of these endpoints will communicate in one of four different modes: <i>control</i>, <i>isochronous</i>, <i>bulk</i>, or <i>interrupt</i>. A device always has at least one endpoint. This endpoint has address 0 and is a control endpoint and is used to give commands to and extract basic data, such as descriptors, from the device. Each endpoint, except the control endpoint, is unidirectional.</p>
<p>The endpoints in a device are grouped into interfaces. An interface is a logical unit within a device, e.g., a compound device with both a keyboard and a trackball, would present one interface for each. An interface can sometimes be set into different modes, called alternate settings, which affects how it operates. Different alternate settings can have different endpoints within it.</p>
<p>A device may operate in different configurations. Depending on the configuration, the device may present different sets of endpoints and interfaces.</p>
<p>The bus enumeration of the USB bus proceeds in several steps:</p>
<ol> <li>Any interface specific driver can attach to the device.</li> <li>If none is found, generic interface class drivers can attach.</li>
</ol> <h2>SYSCTL VARIABLES</h2>
<p>The following variables are available as both <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) variables and loader(8) tunables:</p>
<dl> 
<dt><var>hw.usb.debug</var></dt> 
<dd>Debug output level, where 0 is debugging disabled and larger values increase debug message verbosity. Default is 0.</dd>
</dl> <h2>SEE ALSO</h2>
<p>The USB specifications can be found at:</p>

<p>http://www.usb.org/developers/docs/</p>
<p>libusb(3), aue(4), axe(4), axge(4), cue(4), ehci(4), kue(4), mos(4), ohci(4), pci(4), rue(4), ucom(4), udav(4), uhci(4), uhid(4), ukbd(4), ulpt(4), umass(4), ums(4), uplcom(4), urio(4), uvscom(4), xhci(4) usbconfig(8), usbdi(9),</p> <h2>STANDARDS</h2>
<p>The <code>usb</code> module complies with the USB 2.0 standard.</p> <h2>HISTORY</h2>
<p>The <code>usb</code> module has been inspired by the NetBSD USB stack initially written by Lennart Augustsson. The <code>usb</code> module was written by Hans Petter Selasky &lt;<a href="mailto:hselasky@FreeBSD.org">hselasky@FreeBSD.org</a>&gt;.</p>
