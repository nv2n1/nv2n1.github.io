---
title: "usbipd(8)"
name: "usbipd"
section: "8"
letter: "u"
url: "/docs/linux/man/8-usbipd/"
description: "usbipd – USB/IP server daemon"
---

<p>usbipd – USB/IP server daemon</p> <h2>SYNOPSIS</h2>
<pre><code>usbipd [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>usbipd</b> provides USB/IP clients access to exported USB devices.</p>
<p>Devices have to explicitly be exported using <b>usbip bind</b> before usbipd makes them available to other hosts.</p>
<p>The daemon accepts connections from USB/IP clients on TCP port 3240 by default.</p>
 <h2>OPTIONS</h2>
<p><b>-4</b>, <b>--ipv4</b></p>
<dl> 
 
<dd>Bind to IPv4. Default is both.</dd>
</dl>
<p><b>-6</b>, <b>--ipv6</b></p>
<dl> 
 
<dd>Bind to IPv6. Default is both.</dd>
</dl>
<p><b>-e</b>, <b>--device</b></p>
<dl> 
 
<dd>Run in device mode. Rather than drive an attached device, create a virtual UDC to bind gadgets to.</dd>
</dl>
<p><b>-D</b>, <b>--daemon</b></p>
<dl> 
 
<dd>Run as a daemon process.</dd>
</dl>
<p><b>-d</b>, <b>--debug</b></p>
<dl> 
 
<dd>Print debugging information.</dd>
</dl>
<p><b>-PFILE</b>, <b>--pid FILE</b></p>
<dl> 
 
<dd>Write process id to FILE. <br/> If no FILE specified, use /var/run/usbipd.pid</dd>
</dl>
<p><b>-tPORT</b>, <b>--tcp-port PORT</b></p>
<dl> 
 
<dd>Listen on TCP/IP port PORT.</dd>
</dl>
<p><b>-h</b>, <b>--help</b></p>
<dl> 
 
<dd>Print the program help message and exit.</dd>
</dl>
<p><b>-v</b>, <b>--version</b></p>
<dl> 
 
<dd>Show version.</dd>
</dl> <h2>LIMITATIONS</h2>
<p><b>usbipd</b> offers no authentication or authorization for USB/IP. Any USB/IP client can connect and use exported devices.</p>
 <h2>EXAMPLES</h2><p> server:# modprobe usbip-host</p>
<p> <br/> server:# usbipd -D <br/> - Start usbip daemon.</p>
<p> <br/> server:# usbip list --local <br/> - List driver assignments for usb devices.</p>
<p> <br/> server:# usbip bind --busid=1-2 <br/> - Bind usbip-host.ko to the device of busid 1-2. <br/> - A usb device 1-2 is now exportable to other hosts! <br/> - Use 'usbip unbind --busid=1-2' when you want to shutdown exporting and use the device locally.</p>
<p>The following example shows the usage of device mode</p>
<p> <br/> server:# modprobe usbip-vudc <br/> - Use /sys/class/udc/ interface. <br/> - usbip-host is independent of this module.</p>
<p> <br/> server:# usbipd -e -D <br/> - Start usbip daemon in device mode.</p>
<p> <br/> server:# modprobe g_mass_storage file=/tmp/tmp.img <br/> - Bind a gadget to usbip-vudc. <br/> - in this example, a mass storage gadget is bound.</p>
<p> <br/> server:# usbip list --device <br/> - List gadgets exported by local usbipd server.</p>
<p> <br/> server:# modprobe -r g_mass_storage <br/> - Unbind a gadget from usbip-vudc. <br/> - in this example, the previous mass storage gadget is unbound.</p>
 <h2>SEE ALSO</h2>
<p><b>usbip</b><b>(8)</b><b></b><b></b></p>
