---
title: "Device::USB::DevInterface(3)"
name: "device-usb-devinterface"
section: "3"
letter: "d"
url: "/docs/linux/man/3-device-usb-devinterface/"
description: "Device::USB::DevInterface – Access a device interface returned by libusb."
---

<h2>Device::USB::DevInterface</h2>
<p>This class encapsulates a USB Device Interface and the methods that object would support.</p> <h2>NAME</h2>
<p>Device::USB::DevInterface - Access a device interface returned by libusb.</p> <h2>VERSION</h2>
<p>Version 0.38</p> <h2>SYNOPSIS</h2>
<p>Device::USB:DevInterface provides a Perl object for accessing an interface of a configuration of a USB device using the libusb library.</p><pre><code>    use Device::USB;
    my $usb = Device::USB-&gt;new();
    my $dev = $usb-&gt;find_device( $VENDOR, $PRODUCT );
    printf "Device: %04X:%04X\n", $dev-&gt;idVendor(), $dev-&gt;idProduct();
    $dev-&gt;open();
    my $cfg = $dev-&gt;config()-&gt;[0];
    my $inter = $cfg-&gt;interfaces()-&gt;[0];
    print "Interface:", $inter-&gt;bInterfaceNumber(),
       " name: ", $dev-&gt;get_string_simple($iter-&gt;iInterface()), 
       ": endpoint count: ", $inter-&gt;nNumEndpoints(), "\n";</code></pre><p>See USB specification for an explanation of the attributes of an interface.</p><h2>DESCRIPTION</h2>
<p>This module defines a Perl object that represents the data associated with a USB device configuration's interface. The object provides read-only access to the important data associated with the interface.</p> <h3>METHODS</h3>
<p>There are several accessor methods that return data from the interface. Each is named after the field that they return. These accessors include:</p>
<dl> 
<dt>bInterfaceNumber</dt> 
<dd>The 0-based number of this interface.</dd> 
<dt>bAlternateSetting</dt> 
<dd>Value used to select this alternate setting for the interface specified in bInterfaceNumber.</dd> 
<dt>bNumEndpoints</dt> 
<dd>Number of endpoints (excluding endpoint 0) available on this interface. If the value is 0, only the control interface is supported.</dd> 
<dt>bInterfaceClass</dt> 
<dd>Class code as specified by the USB-IF. A value of 0xff is a vendor-specific interface class.</dd> 
<dt>bInterfaceSubClass</dt> 
<dd>Subclass code specified by the USB-IF. If bInterfaceClass is not 0xff, this field must use only subclasses specified by the USB-IF.</dd> 
<dt>bInterfaceProtocol</dt> 
<dd>The InterfaceProtocol as specified by the USB-IF. A value of 0xff uses a vendor-specific protocol.</dd> 
<dt>iInterface</dt> 
<dd>Returns the index of the string descriptor describing this interface. The string can be retrieved using the method &quot;Device::USB::Device::get_string_simple&quot;.</dd> 
<dt>endpoints</dt> 
<dd>Returns a list of endpoint objects associated with this interface.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<p>This is an explanation of the diagnostic and error messages this module can generate.</p> <h2>DEPENDENCIES</h2>
<p>This module depends on the Carp, Inline and Inline::C modules, as well as the strict and warnings pragmas. Obviously, libusb must be available since that is the entire reason for the module's existence.</p> <h2>AUTHOR</h2>
<p>G. Wade Johnson (gwadej at cpan dot org) Paul Archer (paul at paularcher dot org)</p>
<p>Houston Perl Mongers Group</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-device-usb@rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Device::USB&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Thanks go to various members of the Houston Perl Mongers group for input on the module. But thanks mostly go to Paul Archer who proposed the project and helped with the development.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2006-2013 Houston Perl Mongers</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
