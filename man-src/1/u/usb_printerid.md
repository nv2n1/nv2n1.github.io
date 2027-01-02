---
title: "usb_printerid(1)"
name: "usb_printerid"
section: "1"
letter: "u"
url: "/docs/linux/man/1-usb_printerid/"
description: "usb_printerid – prints the ID of the printer on a USB port"
---

<p>usb_printerid – prints the ID of the printer on a USB port</p> <h2>SYNOPSIS</h2>
<pre><code>usb_printerid [options] /dev/usb/lpNNN</code></pre><h2>DESCRIPTION</h2>
<p><b>usb_printerid</b> prints the identification of the printer on a USB port using the ioctl control <b>LPIOC_GET_DEVICE_ID</b>.</p>
 <h2>EXAMPLES</h2>
<p>Print the USB info before and after downloading the firmware.</p>

<pre># usb_printerid /dev/usb/lp0
GET_DEVICE_ID string:
MFG:Hewlett-Packard;MDL:HP LaserJet 1020;CMD:ACL;CLS:PRINTER;\
DES:HP LaserJet 1020;
# cp /var/lib/foo2zjs/firmware/sihp1020.dl /dev/usb/lp0
# usb_printerid /dev/usb/lp0
GET_DEVICE_ID string:
MFG:Hewlett-Packard;MDL:HP LaserJet 1020;CMD:ACL;CLS:PRINTER;\
DES:HP LaserJet 1020;FWVER:20050309;
</pre>
 <h2>FILES</h2>
<p><b>/usr/bin/usb_printerid,</b> <b>/var/lib/foo2zjs/firmware/*</b></p> <h2>SEE ALSO</h2>
<p><b>arm2hpdl</b>(1)</p> <h2>AUTHOR</h2>
<p>Rick Richardson &lt;rick.richardson@comcast.net&gt; <br/> http://foo2zjs.rkkda.com/</p>
