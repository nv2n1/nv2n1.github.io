---
title: "Device::USB::FAQ(3)"
name: "device-usb-faq"
section: "3"
letter: "d"
url: "/docs/linux/man/3-device-usb-faq/"
description: "Device::USB::FAQ – Frequently Asked Questions for Device::USB"
---

<p>Device::USB::FAQ – Frequently Asked Questions for Device::USB</p> <h2>SYNOPSIS</h2>
<pre><code>perldoc Device::USB::FAQ</code></pre><h2>DESCRIPTION</h2>
<p>This is an attempt to answer some of the frequently asked questions about the Device::USB module</p> <h2>QUESTIONS</h2> <h3>Which platforms does Device::USB support?</h3>
<p>&quot;Device:USB&quot; supports any platform that &quot;libusb&quot; supports. This list currently includes Linux, FreeBSD, NetBSD, OpenBSD, Darwin, and MacOS X.</p>
<p>There is a port of the &quot;libusb&quot; library to the Windows environment called &quot;LibUsb-Win32&quot;. Because I don't have a development environment for testing this library, &quot;Device::USB&quot; does not yet support this library.</p> <h3>Do I have to use Device::USB as root?</h3>
<p>By default, access to the USB devices on a Unix-based system appear to be limited to the root account. This usually causes access to most of the &quot;libusb&quot; features to fail with a permission error.</p>
<p>Using the &quot;Device::USB&quot; module as root avoids this feature, but is not very satisfying from a security standpoint. (See the next question for more options.)</p> <h3>How do I enable use of Device::USB as a non-root user?</h3>
<p>Some of the attributes of USB devices are available to non-root users, but accessing many of the more interesting features require special privileges. According to the libusb source, the open() function requires either device nodes to be present or the usbfs file system to be mounted in specific locations. Those places in order are:</p>
<dl> 
<dt>1)</dt> 
<dd><i>/dev/bus/usb</i> - pre-2.6.11: via devfs / post-2.6.11: via udev</dd> 
<dt>2)</dt> 
<dd><i>/proc/bus/usb</i> - usbfs</dd>
</dl>
<p>Look in both locations on your system for which of these two methods your libusb will use.</p>
<p>No matter which method your system uses, you will probably want to create a separate group to control access. Run this command to add a system group:</p>

<pre>  addgroup --system usb
</pre>
<p>or</p>

<pre>  groupadd --system usb
</pre>
<p>You can then add users to that group to allow access to your usb devices.</p>
<p><i>DEVFS / HOTPLUG</i></p>
<p>TODO</p>
<p><i>UDEV</i></p>
<p>If you use Debian/Ubuntu, look in the <i>/etc/udev/permissions.rules</i> file. If you want to allow global access to all usb devices, make this change:</p>
<p>Change this: <br/> SUBSYSTEM==&quot;usb_device&quot;, MODE=&quot;0664&quot;</p>
<p>To this: <br/> SUBSYSTEM==&quot;usb_device&quot;, MODE=&quot;0664&quot;, GROUP=&quot;usb&quot;</p>
<p>After you reboot, all usb devices will inherit the mode and group specified.</p>
<p>If you want to only change permissions for certain devices, you can add this on one line and adjust the product and vendor IDs:</p>

<pre>  SUBSYSTEM==&quot;usb_device&quot;, GROUP=&quot;usb&quot;, \
    SYSFS{idVendor}==&quot;1234&quot;, SYSFS{idProduct}==&quot;1234&quot;
</pre>
<p><i>USBFS</i></p>
<p>The usbfs defaults to root as the user and group. This can be changed in the <i>/etc/fstab</i> by adding the following on one line:</p>

<pre>  none /proc/bus/usb usbfs noauto,\
      listuid=0,listgid=118,listmode=0664,\
      busuid=0,busgid=118,busmode=0775,\
      devuid=0,devgid=118,devmode=0664\
      0 0
</pre>
<p>The value 118 in the above should be replaced with the group id of your usb group (created above). The list* values are to allow listing devices, the bus* is to control access to the bus directories and the dev* values control access to the device files. This approach does not allow the kind of granular permission that the udev approach gives, so it is all or nothing unless permissions are changed programmatically.</p>
<p>If your <i>/etc/fstab</i> file already has a line for <i>/proc/bus/usb</i>, add the options above to the line that is already there rather than adding the new line. For example, you would change</p>

<pre>  usbfs   /proc/bus/usb   usbfs   noauto  0 0
</pre>
<p>to</p>

<pre>  usbfs   /proc/bus/usb   usbfs  noauto,\
      listuid=0,listgid=118,listmode=0664,\
      busuid=0,busgid=118,busmode=0775,\
      devuid=0,devgid=118,devmode=0664\
      0 0
</pre>
<p>Once again, this needs to be all on one line with the &quot;\&quot; characters removed.</p> <h2>SEE ALSO</h2>
<p>Device::USB and the &quot;libusb&quot; library site at &lt;http://libusb.sourceforge.net/&gt;.</p> <h2>AUTHOR</h2>
<p>G. Wade Johnson (gwadej at cpan dot org) Paul Archer (paul at paularcher dot org)</p>
<p>Houston Perl Mongers Group</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Thanks go to various users who submitted questions and answers for the list. In particular, Anthony L. Awtrey who contributed the first FAQ answer.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2006-2013 Houston Perl Mongers</p>
<p>This document is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
