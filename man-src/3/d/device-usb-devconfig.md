---
title: "Device::USB::DevConfig(3)"
name: "device-usb-devconfig"
section: "3"
letter: "d"
url: "/docs/linux/man/3-device-usb-devconfig/"
description: "Device::USB::DevConfig – Access the device configuration returned by libusb."
---

<h2>Device::USB::DevConfig</h2>
<p>This class encapsulates a USB Device Configuration and the methods that object would support.</p> <h2>NAME</h2>
<p>Device::USB::DevConfig - Access the device configuration returned by libusb.</p> <h2>VERSION</h2>
<p>Version 0.38</p> <h2>SYNOPSIS</h2>
<p>Device::USB:DevConfig provides a Perl object for accessing a configuration of a USB device using the libusb library.</p><pre><code>    use Device::USB;
    my $usb = Device::USB-&gt;new();
    my $dev = $usb-&gt;find_device( $VENDOR, $PRODUCT );
    printf "Device: %04X:%04X\n", $dev-&gt;idVendor(), $dev-&gt;idProduct();
    $dev-&gt;open();
    my $cfg = $dev-&gt;config()-&gt;[0];
    print "Config:", $cfg-&gt;iConfiguration(), ": interface count: ",
       $cfg-&gt;nNumInterfaces(), "\n";</code></pre><p>See USB specification for an explanation of the attributes of a configuration.</p><h2>DESCRIPTION</h2>
<p>This module defines a Perl object that represents the data associated with a USB device's configuration. The object provides read-only access to the important data associated with the configuration.</p> <h3>METHODS</h3>
<p>There are several accessor methods that return data from the configuration. Each is named after the field that they return. These accessors include:</p>
<dl> 
<dt>wTotalLength</dt> 
<dd>Returns the total length of the data returned for this configuration.</dd> 
<dt>bNumInterfaces</dt> 
<dd>Returns the number of interfaces supported by this configuration.</dd> 
<dt>interfaces</dt> 
<dd>Returns a list of lists of interface objects associated with this configuration. Each of the inner lists is a set of alternate versions of that interface.</dd> 
<dt>bConfigurationValue</dt> 
<dd>Returns the value passed to SetConfiguration to select this configuration.</dd> 
<dt>iConfiguration</dt> 
<dd>Returns the index of the string descriptor describing this configuration. The string can be retrieved using the method &quot;Device::USB::Device::get_string_simple&quot;.</dd> 
<dt>bmAttributes</dt> 
<dd>Returns a bitmap listing the attributes. The bits a number starting with the LSB as 0. Bit 6 is 1 if the device is self-powered. Bit 5 is 1 if the device supports Remote Wakeup.</dd> 
<dt>MaxPower</dt> 
<dd>Returns the Maximum power consumption in mA. This value is not in units of 2mA as in the spec, but in actual mA.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<p>This is an explanation of the diagnostic and error messages this module can generate.</p> <h2>DEPENDENCIES</h2>
<p>This module depends on the Carp, Inline and Inline::C modules, as well as the strict and warnings pragmas. Obviously, libusb must be available since that is the entire reason for the module's existence.</p> <h2>AUTHOR</h2>
<p>G. Wade Johnson (gwadej at cpan dot org) Paul Archer (paul at paularcher dot org)</p>
<p>Houston Perl Mongers Group</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-device-usb@rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Device::USB&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Thanks go to various members of the Houston Perl Mongers group for input on the module. But thanks mostly go to Paul Archer who proposed the project and helped with the development.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2006-2013 Houston Perl Mongers</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
