---
title: "usb_template(4)"
name: "usb_template"
section: "4"
letter: "u"
url: "/docs/linux/man/4-usb_template/"
description: "usb_template – USB device side templates"
---

<p><code>usb_template</code> – USB device side templates</p> <h2>SYNOPSIS</h2>
<p>To compile this module into the kernel, place the following line in your kernel configuration file:</p><p>device usb_template</p><p>To load the module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>usb_template_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>usb_template</code> module implements various USB templates that are needed when programming an USB device side driver. A USB template consists of an USB device descriptor, one or more USB configuration descriptors, one or more USB interface descriptors, one or more USB endpoint descriptors, USB strings and additional USB descriptors. USB templates are selected using the <var>hw.usb.template</var> sysctl and tunable, or by using the usbconfig(8) <code>set_template</code> subcommand. Changing the <var>hw.usb.template</var> sysctl triggers reenumeration by the USB host; changes to other sysctls may not be visible to the host until reenumeration is performed.</p>
<p>Available templates are:</p>
<table> <tr> <td><i>Value</i></td> <td><i>Description</i></td> </tr> <tr> <td><code>0</code></td> <td>USB Mass Storage, see cfumass(4)</td> </tr> <tr> <td><code>1</code></td> <td>CDC Ethernet, see cdce(4)</td> </tr> <tr> <td><code>2</code></td> <td>Media Transfer Protocol (MTP)</td> </tr> <tr> <td><code>3</code></td> <td>USB serial port, see umodem(4)</td> </tr> <tr> <td><code>4</code></td> <td>USB audio</td> </tr> <tr> <td><code>5</code></td> <td>USB keyboard</td> </tr> <tr> <td><code>6</code></td> <td>USB mouse</td> </tr> <tr> <td><code>7</code></td> <td>USB phone</td> </tr> <tr> <td><code>8</code></td> <td>CDC Ethernet and serial port</td> </tr> <tr> <td><code>9</code></td> <td>USB MIDI</td> </tr> <tr> <td><code>10</code></td> <td>CDC Ethernet, serial port, and storage</td> </tr> <tr> <td><code>11</code></td> <td>CDC Ethernet Emulation Model, see cdceem(4)</td> </tr>
</table> <h2>SYSCTL VARIABLES</h2>
<p>The following variables are available as both <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) variables and loader(8) tunables:</p>
<dl> 
<dt><var>hw.usb.template</var></dt> 
<dd>Currently selected template. Set to -1 to make the device disappear from the USB host point of view.</dd> 
<dt><var>hw.usb.template_power</var></dt> 
<dd>USB bus power consumption in mA at 5V. Must be between 0 and 500. Setting to 0 marks the device as self-powered. Defaults to 500mA.</dd> 
<dt><var>hw.usb.templates.N</var></dt> 
<dd>Configuration for template number <var>N</var>.</dd> 
<dt><var>hw.usb.templates.N.vendor_id</var></dt> 
<dd>16-bit vendor identifier (VID), usually assigned by USB-IF.</dd> 
<dt><var>hw.usb.templates.N.product_id</var></dt> 
<dd>16-bit product identifier (PID).</dd> 
<dt><var>hw.usb.templates.N.manufacturer</var></dt> 
<dd>String containing human-readable manufacturer name.</dd> 
<dt><var>hw.usb.templates.N.product</var></dt> 
<dd>String containing human-readable product name.</dd>
</dl> <h2>SEE ALSO</h2>
<p>cfumass(4), usb(4), usfs(4), usbconfig(8)</p> <h2>STANDARDS</h2>
<p>The <code>usb_template</code> module complies to the USB 1.0, 2.0 and 3.0 standard.</p> <h2>HISTORY</h2>
<p>The <code>usb_template</code> module was written by Hans Petter Selasky &lt;<a href="mailto:hselasky@FreeBSD.org">hselasky@FreeBSD.org</a>&gt;.</p>
