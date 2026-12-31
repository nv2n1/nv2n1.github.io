---

title: "hp-config_usb_printer(1)"
name: "hp-config_usb_printer"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hp-config_usb_printer/"
description: "Udev invokes this tool. Tool detects the plugin, Smart Install (C/DVD-ROM) issues and notifies to logged-in user. Tool also downloads firmware to the device."
---

<p>Udev invokes this tool. Tool detects the plugin, Smart Install (C/DVD-ROM) issues and notifies to logged-in user. Tool also downloads firmware to the device.</p> <h2>SYNOPSIS</h2>
<pre><code>hp-config_usb_printer [OPTIONS] [USB bus:device]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt>Set the logging level:</dt> 
<dd>-l&lt;level&gt; or --logging=&lt;level&gt; &lt;level&gt;: none, info*, error, warn, debug (*default)</dd> 
<dt>Run in debug mode:</dt> 
<dd>-g (same as option: -ldebug)</dd> 
<dt>This help information:</dt> 
<dd>-h or --help</dd>
</dl> <h2>USB BUSDEVICE</h2>
<dl> 
<dt>USB bus:device :</dt> 
<dd>&quot;xxx:yyy&quot; where 'xxx' is the USB bus and 'yyy' is the USB device. (Note: The ':' and all leading zeros must be present.) Use the 'lsusb' command to obtain this information.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>USB, IDs specified:</dt> 
<dd>$hp-config_usb_printer 001:002</dd>
</dl> <h2>NOTES</h2>
<dl> 
<dt>1. Using 'lsusb' to obtain USB IDs: (example)</dt> 
 
<dt> $ lsusb</dt> 
 
<dt> Bus 003 Device 011: ID 03f0:c202 Hewlett-Packard</dt> 
 
<dt> $ hp-config_usb_printer 003:011</dt> 
 
<dt> (Note: You may have to run 'lsusb' from /sbin or another location. Use '$ locate lsusb' to determine this.)</dt> 

</dl> <h2>AUTHOR</h2>
<p>HPLIP (HP Linux Imaging and Printing) is an HP developed solution for printing, scanning, and faxing with HP inkjet and laser based printers in Linux.</p> <h2>REPORTING BUGS</h2>
<p>The HPLIP Launchpad.net site <b>https://launchpad.net/hplip</b> is available to get help, report bugs, make suggestions, discuss the HPLIP project or otherwise contact the HPLIP Team.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2001-18 HP Development Company, L.P.</p>
<p>This software comes with ABSOLUTELY NO WARRANTY. This is free software, and you are welcome to distribute it under certain conditions. See COPYING file for more details.</p>
