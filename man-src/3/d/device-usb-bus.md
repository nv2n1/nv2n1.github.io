---
title: "Device::USB::Bus(3)"
name: "device-usb-bus"
section: "3"
letter: "d"
url: "/docs/linux/man/3-device-usb-bus/"
description: "Device::USB::Bus – Use libusb to access USB devices."
---

<p>Device::USB::Bus – Use libusb to access USB devices.</p> <h2>VERSION</h2>
<p>Version 0.38</p> <h2>SYNOPSIS</h2>
<p>This class encapsulates the USB bus structure and provides methods for retrieving data from it. This class is not meant to be used alone, it is part of the Device::USB package.</p><p>Device:USB:LibUSB provides a Perl wrapper around the libusb library. This supports Perl code controlling and accessing USB devices.</p><pre><code>    use Device::USB;
    my $usb = Device::USB-&gt;new();
    foreach my $bus ($usb-&gt;list_busses())
    {
        print $bus-&gt;dirname(), ":\n";
        foreach my $dev ($bus-&gt;devices())
        {
            print "\t", $dev-&gt;filename(), "\n";
        }
    }</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a Perl interface to the bus structures returned by the libusb library. This library supports a read-only interface to the data libusb returns about a USB bus.</p> <h2>FUNCTIONS</h2>
<dl> 
<dt>dirname</dt> 
<dd>Return the directory name associated with this bus.</dd> 
<dt>location</dt> 
<dd>Return the location value associated with this bus.</dd> 
<dt>devices</dt> 
<dd>In array context, it returns a list of Device::USB::Device objects representing all of the devices on this bus. In scalar context, it returns a reference to that array.</dd> 
<dt>find_device_if</dt> 
<dd>Find a particular USB device based on the supplied predicate coderef. If more than one device would satisfy the predicate, the first one found is returned.</dd>
</dl> <dl> 
<dt>pred</dt> 
<dd>the predicate used to select a device</dd>
</dl> <p>returns a device reference or undef if none was found.</p> <dl> 
<dt>list_devices_if This method provides a flexible interface for finding devices. It takes a single coderef parameter that is used to test each discovered device. If the coderef returns a true value, the device is returned in the list of matching devices, otherwise it is not.</dt> 

</dl> <dl> 
<dt>pred</dt> 
<dd>coderef to test devices.</dd>
</dl> <p>For example,</p>

<pre>    my @devices = $bus-&gt;list_devices_if(
        sub { Device::USB::CLASS_HUB == $_-&gt;bDeviceClass() }
    );
</pre>
<p>Returns all USB hubs found on this bus. The device to test is available to the coderef in the $_ variable for simplicity.</p> <h2>DIAGNOSTICS</h2>
<p>This is an explanation of the diagnostic and error messages this module can generate.</p> <h2>DEPENDENCIES</h2>
<p>This module depends on the Carp and Device::USB, as well as the strict and warnings pragmas. Obviously, libusb must be available since that is the entire reason for the module's existence.</p> <h2>AUTHOR</h2>
<p>G. Wade Johnson (gwadej at cpan dot org) Paul Archer (paul at paularcher dot org)</p>
<p>Houston Perl Mongers Group</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-device-usb@rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Device::USB&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Thanks go to various members of the Houston Perl Mongers group for input on the module. But thanks mostly go to Paul Archer who proposed the project and helped with the development.</p>
<p>Thanks also go to Josep Monés Teixidor, Mike McCauley, and Tony Awtrey for spotting, reporting, and (sometimes) fixing bugs.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2006-2013 Houston Perl Mongers</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
