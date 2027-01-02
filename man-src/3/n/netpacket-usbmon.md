---
title: "NetPacket::USBMon(3)"
name: "netpacket-usbmon"
section: "3"
letter: "n"
url: "/docs/linux/man/3-netpacket-usbmon/"
description: "NetPacket::USBMon – Assemble and disassemble USB packets captured via Linux USBMon interface."
---

<p>NetPacket::USBMon – Assemble and disassemble USB packets captured via Linux USBMon interface.</p> <h2>VERSION</h2>
<p>version 1.8.0</p> <h2>SYNOPSIS</h2>
<pre><code>  use NetPacket::USBMon;
  $usb = NetPacket::USBMon-&gt;decode($raw_pkt);</code></pre><h2>DESCRIPTION</h2>
<p>&quot;NetPacket::USBMon&quot; is a NetPacket decoder of USB packets captured via Linux USBMon interface.</p> <h3>Methods</h3>
<dl> 
<dt>&quot;NetPacket::USBMon-&gt;decode([RAW PACKET])&quot;</dt> 
<dd>Decode a USB packet.</dd>
</dl> <h3>Instance data</h3>
<p>The instance data for the &quot;NetPacket::UDP&quot; object consists of the following fields.</p>
<dl> 
<dt>id</dt> 
<dd>An in-kernel address of the USB Request Block (URB). Stays the same for the transaction submission and completion. <p>Might be truncatted when reading a 64-bit capture with 32-bit file.</p> </dd> 
<dt>type</dt> 
<dd>URB type. Character 'S', 'C' or 'E', for constants USB_TYPE_SUBMISSION, USB_TYPE_CALLBACK or USB_TYPE_ERROR.</dd> 
<dt>xfer_type</dt> 
<dd>Transfer type. USB_XFER_TYPE_ISO, USB_XFER_TYPE_INTR, USB_XFER_TYPE_CONTROL or USB_XFER_TYPE_BULK.</dd> 
<dt>ep</dt> 
<dd>Endpoint identification.</dd>
</dl> <dl> 
<dt>num</dt> 
<dd>Endpoint number.</dd> 
<dt>dir</dt> 
<dd>Transfer direction. &quot;IN&quot; or &quot;OUT&quot;.</dd>
</dl> 
<dl> 
<dt>devnum</dt> 
<dd>Device address.</dd> 
<dt>busnum</dt> 
<dd>Bus number.</dd> 
<dt>flag_setup</dt> 
<dd>Indicates whether setup is present and makes sense.</dd> 
<dt>flag_data</dt> 
<dd>Indicates whether data is present and makes sense.</dd> 
<dt>ts_sec</dt> 
<dd>Timestamp seconds since epoch. Subject to truncation with 32-bit Perl, which should be fine until 2038.</dd> 
<dt>ts_usec</dt> 
<dd>Timestamp microseconds.</dd> 
<dt>status</dt> 
<dd>URB status. Negative errno.</dd> 
<dt>length</dt> 
<dd>Length of data (submitted or actual).</dd> 
<dt>len_cap</dt> 
<dd>Delivered length</dd> 
<dt>setup</dt> 
<dd>Only present for packets with setup_flag turned on. Some contents are dependent on actual request type.</dd>
</dl> <dl> 
<dt>bmRequestType</dt> 
 
<dt>bRequest</dt> 
 
<dt>wValue</dt> 
 
<dt>wIndex</dt> 
 
<dt>wLength</dt> 

</dl> 
<dl> 
<dt>iso</dt> 
<dd>Only present for isochronous transfers.</dd>
</dl> <dl> 
<dt>error_count</dt> 
 
<dt>numdesc</dt> 

</dl> 
<dl> 
<dt>interval</dt> 
<dd>Isochronous packet response rate.</dd> 
<dt>start_frame</dt> 
<dd>Only applicable to isochronous transfers.</dd> 
<dt>xfer_flags</dt> 
<dd>A copy of URB's transfer_flags.</dd> 
<dt>ndesc</dt> 
<dd>Actual number of isochronous descriptors.</dd> 
<dt>data</dt> 
<dd>Packet payload.</dd>
</dl> <h3>Exports</h3>
<dl> 
<dt>default</dt> 
<dd>none</dd> 
<dt>exportable</dt> 
<dd>USB_TYPE_SUBMISSION, USB_TYPE_CALLBACK, USB_TYPE_ERROR, USB_XFER_TYPE_ISO, USB_XFER_TYPE_INTR, USB_XFER_TYPE_CONTROL, USB_XFER_TYPE_BULK, USB_FLAG_SETUP_IRRELEVANT, USB_FLAG_SETUP_RELEVANT, USB_FLAG_DATA_ERROR, USB_FLAG_DATA_INCOMING, USB_FLAG_DATA_OUTGOING, USB_FLAG_DATA_PRESENT, USB_TYPE_VENDOR</dd> 
<dt>tags</dt> 
<dd>The following tags group together related exportable items.</dd>
</dl> <dl> 
<dt>&quot;:types&quot;</dt> 
<dd>USB_TYPE_SUBMISSION, USB_TYPE_CALLBACK, USB_TYPE_ERROR</dd> 
<dt>&quot;:xfer_types&quot;</dt> 
<dd>USB_XFER_TYPE_ISO, USB_XFER_TYPE_INTR, USB_XFER_TYPE_CONTROL, USB_XFER_TYPE_BULK</dd> 
<dt>&quot;:setup_flags&quot;</dt> 
<dd>USB_FLAG_SETUP_IRRELEVANT, USB_FLAG_SETUP_RELEVANT</dd> 
<dt>&quot;:data_flags&quot;</dt> 
<dd>USB_FLAG_DATA_ERROR, USB_FLAG_DATA_INCOMING, USB_FLAG_DATA_OUTGOING, USB_FLAG_DATA_PRESENT</dd> 
<dt>&quot;:setup_types&quot;</dt> 
<dd>USB_TYPE_VENDOR</dd> 
<dt>&quot;:ALL&quot;</dt> 
<dd>All the above exportable items.</dd>
</dl>  <h2>COPYRIGHT</h2>
<p>Copyright (c) 2013 Lubomir Rintel.</p>
<p>This module is free software. You can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Lubomir Rintel &lt;lkundrak@v3.sk&gt;</p>
