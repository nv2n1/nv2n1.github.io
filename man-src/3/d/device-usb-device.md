---
title: "Device::USB::Device(3)"
name: "device-usb-device"
section: "3"
letter: "d"
url: "/docs/linux/man/3-device-usb-device/"
description: "Device::USB::Device – Use libusb to access USB devices."
---

<h2>Device::USB::Device</h2>
<p>This class encapsulates the USB device structure and the methods that may be applied to it.</p> <h2>NAME</h2>
<p>Device::USB::Device - Use libusb to access USB devices.</p> <h2>VERSION</h2>
<p>Version 0.38</p> <h2>SYNOPSIS</h2>
<p>Device:USB::Device provides a Perl object for accessing a USB device using the libusb library.</p><pre><code>    use Device::USB;
    my $usb = Device::USB-&gt;new();
    my $dev = $usb-&gt;find_device( $VENDOR, $PRODUCT );
    printf "Device: %04X:%04X\n", $dev-&gt;idVendor(), $dev-&gt;idProduct();
    print "Manufactured by ", $dev-&gt;manufacturer(), "\n",
          " Product: ", $dev-&gt;product(), "\n";
    $dev-&gt;set_configuration( $CFG );
    $dev-&gt;control_msg( @params );
    ...</code></pre><p>See the libusb manual for more information about most of the methods. The functionality is generally the same as the libusb function whose name is the method name prepended with "usb_".</p><h2>DESCRIPTION</h2>
<p>This module defines a Perl object that represents the data and functionality associated with a USB device. The object interface provides read-only access to the important data associated with a device. It also provides methods for almost all of the functions supplied by libusb. Where necessary, the interfaces to these methods were changed to better match Perl usage. However, most of the methods are straight-forward wrappers around their libusb counterparts.</p> <h3>METHODS</h3>
<dl> 
<dt>DESTROY</dt> 
<dd>Close the device connected to the object.</dd> 
<dt>filename</dt> 
<dd>Retrieve the filename associated with the device.</dd> 
<dt>config</dt> 
<dd>In list context, return a list of the configuration structures for this device. In scalar context, return a reference to that list. This method is deprecated in favor of the two new methods: configurations and get_configuration.</dd> 
<dt>configurations</dt> 
<dd>In list context, return a list of the configuration structures for this device. In scalar context, return a reference to that list.</dd> 
<dt>get_configuration</dt> 
<dd>Retrieve the configuration requested by index. The legal values are from 0 to <b>bNumConfigurations()</b> - 1. Negative values access from the back of the list of configurations.</dd>
</dl> <dl> 
<dt>index numeric index of the index to return. If not supplied, use 0.</dt> 

</dl> <p>Returns an object encapsulating the configuration on success, or &quot;undef&quot; on failure.</p> <dl> 
<dt>accessors</dt> 
<dd>There a several accessor methods that return data from the device and device descriptor. Each is named after the field that they return. All of the BCD fields have been changed to floating point numbers, so that you don't have to decode them yourself. <p>The methods include:</p> </dd>
</dl> <dl> 
<dt>bcdUSB</dt> 
 
<dt>bDeviceClass</dt> 
 
<dt>bDeviceSubClass</dt> 
 
<dt>bDeviceProtocol</dt> 
 
<dt>bMaxPacketSize0</dt> 
 
<dt>idVendor</dt> 
 
<dt>idProduct</dt> 
 
<dt>bcdDevice</dt> 
 
<dt>iManufacturer</dt> 
 
<dt>iProduct</dt> 
 
<dt>iSerialNumber</dt> 
 
<dt>bNumConfigurations</dt> 

</dl> 
<dl> 
<dt>manufacturer</dt> 
<dd>Retrieve the manufacture name from the device as a string. Return undef if the device read fails.</dd> 
<dt>product</dt> 
<dd>Retrieve the product name from the device as a string. Return undef if the device read fails.</dd> 
<dt>serial_number</dt> 
<dd>Retrieve the serial number from the device as a string. Return undef if the device read fails.</dd> 
<dt>open</dt> 
<dd>Open the device. If the device is already open, close it and reopen it. <p>If the device fails to open, the reason will be available in $!.</p> </dd> 
<dt>set_configuration</dt> 
<dd>Sets the active configuration of the device.</dd>
</dl> <dl> 
<dt>configuration</dt> 
<dd>the integer specified in the descriptor field bConfigurationValue.</dd>
</dl> <p>returns 0 on success or &lt;0 on error</p>
<p>When using libusb-win32 under Windows, it is important to call set_configuration() after the open() but before any other method calls. Without this call, other methods may not work. This call is not required under Linux.</p> <dl> 
<dt>set_altinterface</dt> 
<dd>Sets the active alternative setting of the current interface for the device.</dd>
</dl> <dl> 
<dt>alternate</dt> 
<dd>the integer specified in the descriptor field bAlternateSetting.</dd>
</dl> <p>returns 0 on success or &lt;0 on error</p> <dl> 
<dt>clear_halt</dt> 
<dd>Clears any halt status on the supplied endpoint.</dd>
</dl> <dl> 
<dt>alternate</dt> 
<dd>the integer specified bEndpointAddress descriptor field.</dd>
</dl> <p>returns 0 on success or &lt;0 on error</p> <dl> 
<dt>reset</dt> 
<dd>Resets the device. This also closes the handle and invalidates this device. This device will be unusable.</dd> 
<dt>claim_interface</dt> 
<dd>Claims the specified interface with the operating system.</dd>
</dl> <dl> 
<dt>interface</dt> 
<dd>The interface value listed in the descriptor field bInterfaceNumber.</dd>
</dl> <p>Returns 0 on success, &lt;0 on failure.</p> <dl> 
<dt>release_interface</dt> 
<dd>Releases the specified interface back to the operating system.</dd>
</dl> <dl> 
<dt>interface</dt> 
<dd>The interface value listed in the descriptor field bInterfaceNumber.</dd>
</dl> <p>Returns 0 on success, &lt;0 on failure.</p> <dl> 
<dt>control_msg</dt> 
<dd>Performs a control request to the default control pipe on a device.</dd>
</dl> <dl> 
<dt>requesttype</dt> 
 
<dt>request</dt> 
 
<dt>value</dt> 
 
<dt>index</dt> 
 
<dt>bytes</dt> 
<dd>Any returned data is placed here. If you don't want any returned data, pass undef.</dd> 
<dt>size</dt> 
<dd>Size of supplied buffer.</dd> 
<dt>timeout</dt> 
<dd>Milliseconds to wait for response.</dd>
</dl> <p>Returns number of bytes read or written on success, &lt;0 on failure.</p> <dl> 
<dt>get_string</dt> 
<dd>Retrieve a string descriptor from the device.</dd>
</dl> <dl> 
<dt>index</dt> 
<dd>The index of the string in the string list.</dd> 
<dt>langid</dt> 
<dd>The language id used to specify which of the supported languages the string should be encoded in.</dd>
</dl> <p>Returns a Unicode string. The function returns undef on error.</p> <dl> 
<dt>get_string_simple</dt> 
<dd>Retrieve a string descriptor from the device.</dd>
</dl> <dl> 
<dt>index</dt> 
<dd>The index of the string in the string list.</dd>
</dl> <p>Returns a C-style string if successful, or undef on error.</p> <dl> 
<dt>get_descriptor</dt> 
<dd>Retrieve a descriptor from the device</dd>
</dl> <dl> 
<dt>type</dt> 
<dd>The type of descriptor to retrieve.</dd> 
<dt>index</dt> 
<dd>The index of that descriptor in the list of descriptors of that type.</dd>
</dl> <p>TODO: This method needs major rewrite to be Perl-ish. I need to provide a better way to specify the type (or at least document which are available), and I need to return a Perl data structure, not a buffer of binary data.</p> <dl> 
<dt>get_descriptor_by_endpoint</dt> 
<dd>Retrieve an endpoint-specific descriptor from the device</dd>
</dl> <dl> 
<dt>ep</dt> 
<dd>Endpoint to query.</dd> 
<dt>type</dt> 
<dd>The type of descriptor to retrieve.</dd> 
<dt>index</dt> 
<dd>The index of that descriptor in the list of descriptors.</dd> 
<dt>buf</dt> 
<dd>Buffer into which to write the requested descriptor</dd> 
<dt>size</dt> 
<dd>Max size to read into the buffer.</dd>
</dl> <p>TODO: This method needs major rewrite to be Perl-ish. I need to provide a better way to specify the type (or at least document which are available), and I need to return a Perl data structure, not a buffer of binary data.</p> <dl> 
<dt>bulk_read</dt> 
<dd>Perform a bulk read request from the specified endpoint.</dd>
</dl> <dl> 
<dt>ep</dt> 
<dd>The number of the endpoint to read</dd> 
<dt>bytes</dt> 
<dd>Buffer into which to write the requested data.</dd> 
<dt>size</dt> 
<dd>Max size to read into the buffer.</dd> 
<dt>timeout</dt> 
<dd>Maximum time to wait (in milliseconds)</dd>
</dl> <p>The function returns the number of bytes returned or &lt;0 on error.</p>
<p>USB is packet based, not stream based. So using bulk_read() to read part of the packet acts like a <i>peek</i>. The next time you read, all of the packet is still there.</p>
<p>The data is only removed when you read the entire packet. For this reason, you should always call bulk_read() with the total packet size.</p> <dl> 
<dt>interrupt_read</dt> 
<dd>Perform a interrupt read request from the specified endpoint.</dd>
</dl> <dl> 
<dt>ep</dt> 
<dd>The number of the endpoint to read</dd> 
<dt>bytes</dt> 
<dd>Buffer into which to write the requested data.</dd> 
<dt>size</dt> 
<dd>Max size to read into the buffer.</dd> 
<dt>timeout</dt> 
<dd>Maximum time to wait (in milliseconds)</dd>
</dl> <p>The function returns the number of bytes returned or &lt;0 on error.</p> <dl> 
<dt>bulk_write</dt> 
<dd>Perform a bulk write request to the specified endpoint.</dd>
</dl> <dl> 
<dt>ep</dt> 
<dd>The number of the endpoint to write</dd> 
<dt>bytes</dt> 
<dd>Buffer from which to write the requested data.</dd> 
<dt>timeout</dt> 
<dd>Maximum time to wait (in milliseconds)</dd>
</dl> <p>The function returns the number of bytes written or &lt;0 on error.</p> <dl> 
<dt>interrupt_write</dt> 
<dd>Perform a interrupt write request to the specified endpoint.</dd>
</dl> <dl> 
<dt>ep</dt> 
<dd>The number of the endpoint to write</dd> 
<dt>bytes</dt> 
<dd>Buffer from which to write the requested data.</dd> 
<dt>timeout</dt> 
<dd>Maximum time to wait (in milliseconds)</dd>
</dl> <p>The function returns the number of bytes written or &lt;0 on error.</p> <dl> 
<dt>get_driver_np</dt> 
<dd>This function returns the name of the driver bound to the interface specified by the parameter interface.</dd>
</dl> <dl> 
<dt>$interface</dt> 
<dd>The interface number of interest.</dd>
</dl> <p>Returns &quot;undef&quot; on error.</p> <dl> 
<dt>detach_kernel_driver_np</dt> 
<dd>This function will detach a kernel driver from the interface specified by parameter interface. Applications using libusb can then try claiming the interface. Returns 0 on success or &lt; 0 on error.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<p>This is an explanation of the diagnostic and error messages this module can generate.</p>
<dl> 
<dt>Cannot open device: <i>reason string</i></dt> 
<dd>Unable to open the USB device for the reason given.</dd>
</dl> <h2>DEPENDENCIES</h2>
<p>This module depends on the Carp, Inline and Inline::C modules, as well as the strict and warnings pragmas. Obviously, libusb must be available since that is the entire reason for the module's existence.</p> <h2>AUTHOR</h2>
<p>G. Wade Johnson (gwadej at cpan dot org) Paul Archer (paul at paularcher dot org)</p>
<p>Houston Perl Mongers Group</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-device-usb@rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Device::USB&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Thanks go to various members of the Houston Perl Mongers group for input on the module. But thanks mostly go to Paul Archer who proposed the project and helped with the development.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2006-2013 Houston Perl Mongers</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
