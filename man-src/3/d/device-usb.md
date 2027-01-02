---
title: "Device::USB(3)"
name: "device-usb"
section: "3"
letter: "d"
url: "/docs/linux/man/3-device-usb/"
description: "Device::USB – Use libusb to access USB devices. (DEPRECATED)"
---

<p>Device::USB – Use libusb to access USB devices. (DEPRECATED)</p> <h2>VERSION</h2>
<p>Version 0.38</p> <h2>SYNOPSIS</h2>
<p>Device::USB has now been superceded by USB::LibUSB &lt;https://metacpan.org/pod/USB::LibUSB&gt;, which supports the v1.0 libusb API.</p><p>Device::USB provides a Perl wrapper around the libusb library. This supports Perl code controlling and accessing USB devices.</p><pre><code>    use Device::USB;
    my $usb = Device::USB-&gt;new();
    my $dev = $usb-&gt;find_device( $VENDOR, $PRODUCT );
    printf "Device: %04X:%04X\n", $dev-&gt;idVendor(), $dev-&gt;idProduct();
    $dev-&gt;open();
    print "Manufactured by ", $dev-&gt;manufacturer(), "\n",
          " Product: ", $dev-&gt;product(), "\n";
    $dev-&gt;set_configuration( $CFG );
    $dev-&gt;control_msg( @params );
    ...</code></pre><p>See the libusb manual for more information about most of the methods. The functionality is generally the same as the libusb function whose name is the method name prepended with "usb_".</p><h2>DESCRIPTION</h2>
<p>This module is deprecated as of version 0.38. I have not had the time or need to update the module, and no one has been willing to take it over.</p>
<p>This module provides a Perl interface to the C library libusb. This library supports a relatively full set of functionality to access a USB device. In addition to the libusb functionality Device::USB provides a few convenience features that are intended to produce a more Perl-ish interface.</p>
<p>These features include:</p>
<ul> <li>Using the library initializes it, no need to call the underlying usb_init function.</li> <li>Object interface reduces namespace pollution and provides a better interface to the library.</li> <li>The find_device method finds the device associated with a vendor id and product id and creates an appropriate Device::USB::Device object to manipulate the USB device.</li> <li>Object interfaces to the bus and device data structures allowing read access to information about each.</li>
</ul> <h2>Device::USB</h2>
<p>This class provides an interface to the non-bus and non-device specific functions of the libusb library. In particular, it provides interfaces to find busses and devices. It also provides convenience methods that simplify some of the tasks above.</p> <h3>CONSTANTS</h3>
<p>This class provides a set of constants for the defined device classes. The constants defined at this time are:</p>
<ul> <li>CLASS_PER_INSTANCE</li> <li>CLASS_AUDIO</li> <li>CLASS_COMM</li> <li>CLASS_HID</li> <li>CLASS_PRINTER</li> <li>CLASS_MASS_STORAGE</li> <li>CLASS_HUB</li> <li>CLASS_DATA</li> <li>CLASS_VENDOR_SPEC</li>
</ul> <h3>FUNCTIONS</h3>
<dl> 
<dt>new</dt> 
<dd>Create a new Device::USB object for accessing the library.</dd> 
<dt>debug_mode</dt> 
<dd>This class method enables low-level debugging messages from the library interface code.</dd>
</dl> <dl> 
<dt>level</dt> 
<dd>0 disables debugging, 1 enables some debug messages, and 2 enables verbose debug messages <p>Any other values are forced to the nearest endpoint.</p> </dd>
</dl> 
<dl> 
<dt>find_busses</dt> 
<dd>Returns the number of changes since previous call to the function: the number of busses added or removed.</dd> 
<dt>find_devices</dt> 
<dd>Returns the number of changes since previous call to the function: the number of devices added or removed. Should be called after find_busses.</dd> 
<dt>find_device</dt> 
<dd>Find a particular USB device based on the vendor and product ids. If more than one device has the same product id from the same vendor, the first one found is returned.</dd>
</dl> <dl> 
<dt>vendor</dt> 
<dd>the vendor id</dd> 
<dt>product</dt> 
<dd>product id for that vendor</dd>
</dl> <p>returns a device reference or undef if none was found.</p> <dl> 
<dt>find_device_if</dt> 
<dd>Find a particular USB device based on the supplied predicate coderef. If more than one device would satisfy the predicate, the first one found is returned.</dd>
</dl> <dl> 
<dt>pred</dt> 
<dd>the predicate used to select a device</dd>
</dl> <p>returns a device reference or undef if none was found.</p> <dl> 
<dt>list_devices</dt> 
<dd>Find all devices matching a vendor id and optional product id. If called with no parameters, returns a list of all devices. If no product id is given, returns all devices found with the supplied vendor id. If a product id is given, returns all devices matching both the vendor id and product id.</dd>
</dl> <dl> 
<dt>vendor</dt> 
<dd>the optional vendor id</dd> 
<dt>product</dt> 
<dd>optional product id for that vendor</dd>
</dl> <p>returns a list of devices matching the supplied criteria or a reference to that array in scalar context</p> <dl> 
<dt>list_devices_if</dt> 
<dd>This method provides a more flexible interface for finding devices. It takes a single coderef parameter that is used to test each discovered device. If the coderef returns a true value, the device is returned in the list of matching devices, otherwise it is not.</dd>
</dl> <dl> 
<dt>pred</dt> 
<dd>coderef to test devices.</dd>
</dl> <p>For example,</p>

<pre>    my @devices = $usb-&gt;list_devices_if(
        sub { Device::USB::CLASS_HUB == $_-&gt;bDeviceClass() }
    );
</pre>
<p>Returns all USB hubs found. The device to test is available to the coderef in the $_ variable for simplicity.</p> <dl> 
<dt>list_busses</dt> 
<dd>Return the complete list of information after finding busses and devices. <p>By using this function, you do not need to do the find_* calls yourself.</p> <p>returns a reference to an array of busses.</p> </dd> 
<dt>get_busses</dt> 
<dd>Return the complete list of information after finding busses and devices. <p>Before calling this function, remember to call find_busses and find_devices.</p> <p>returns a reference to an array of busses.</p> </dd>
</dl> <h2>LIBRARY INTERFACE</h2>
<p>The raw api of the libusb library is also :</p>
<dl> 
<dt><b>DeviceUSBDebugLevel()</b></dt> 
 
<dt><b>libusb_init()</b></dt> 
 
<dt><b>libusb_find_busses()</b></dt> 
 
<dt><b>libusb_find_devices()</b></dt> 
 
<dt><b>libusb_get_busses()</b></dt> 
 
<dt>libusb_open(void *dev)</dt> 
 
<dt>libusb_close(void *dev)</dt> 
 
<dt>libusb_set_configuration(void *dev, int configuration)</dt> 
 
<dt>libusb_set_altinterface(void *dev, int alternate)</dt> 
 
<dt>libusb_clear_halt(void *dev, unsigned int ep)</dt> 
 
<dt>libusb_reset(void *dev)</dt> 
 
<dt>libusb_get_driver_np(void *dev, int interface, char *name, unsigned int namelen)</dt> 
 
<dt>libusb_detach_kernel_driver_np(void *dev, int interface)</dt> 
 
<dt>libusb_claim_interface(void *dev, int interface)</dt> 
 
<dt>libusb_release_interface(void *dev, int interface)</dt> 
 
<dt>libusb_control_msg(void *dev, int requesttype, int request, int value, int index, char *bytes, int size, int timeout)</dt> 
 
<dt>libusb_get_string(void *dev, int index, int langid, char *buf, size_t buflen)</dt> 
 
<dt>libusb_get_string_simple(void *dev, int index, char *buf, size_t buflen)</dt> 
 
<dt>libusb_get_descriptor(void *dev, unsigned char type, unsigned char index, char *buf, int size)</dt> 
 
<dt>libusb_get_descriptor_by_endpoint(void *dev, int ep, unsigned char type, unsigned char index, char *buf, int size)</dt> 
 
<dt>libusb_bulk_write(void *dev, int ep, char *bytes, int size, int timeout)</dt> 
 
<dt>libusb_bulk_read(void *dev, int ep, char *bytes, int size, int timeout)</dt> 
 
<dt>libusb_interrupt_write(void *dev, int ep, char *bytes, int size, int timeout)</dt> 
 
<dt>libusb_interrupt_read(void *dev, int ep, char *bytes, int size, int timeout)</dt> 
 
<dt><b>lib_get_usb_busses()</b></dt> 
<dd>Return the complete list of information after finding busses and devices. <p>Before calling this function, remember to call find_busses and find_devices.</p> <p>returns a reference to an array of busses.</p> </dd> 
<dt><b>lib_list_busses()</b></dt> 
<dd>Return the complete list of information after finding busses and devices. <p>By using this function, you do not need to do the find_* calls yourself.</p> <p>returns a reference to an array of busses.</p> </dd> 
<dt>lib_find_usb_device( int vendor, int product )</dt> 
<dd>Find a particular device  <pre>   vendor  - the vendor id
   product - product id for that vendor
    </pre> <p>returns a pointer to the device if it is found, NULL otherwise.</p> </dd> 
<dt>lib_debug_mode( int unsafe_level )</dt> 
<dd>Set debugging level: 0: off, 1: some messages, 2: verbose Values outside range are forced into range.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<p>This is an explanation of the diagnostic and error messages this module can generate.</p> <h2>DEPENDENCIES</h2>
<p>This module depends on the Carp, Inline and Inline::C modules, as well as the strict and warnings pragmas. Obviously, libusb must be available since that is the entire reason for the module's existence.</p> <h2>AUTHOR</h2>
<p>G. Wade Johnson (gwadej at cpan dot org) Paul Archer (paul at paularcher dot org)</p>
<p>Houston Perl Mongers Group</p>
<p>Original author: David Davis</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-device-usb@rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Device::USB&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>FOR MORE INFORMATION</h2>
<p>The project is hosted at github &lt;https://github.com/gwadej/perl-device-usb/&gt;. More information on the project, including installation help is available on the Wiki.</p> <h2>LIMITATIONS</h2>
<p>So far, this module has only been tested on Linux. It should work on any OS that supports the libusb library. Several people have reported problems compiling the module on Windows. In theory, it should be possible to make the library work with LibUsb-Win32 &lt;http://libusb-win32.sourceforge.net/&gt;. Without access to a Windows development system, I can't make those changes.</p>
<p>The Interfaces and Endpoints are not yet proper objects. The code to extract this information is not yet written.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Thanks go to various members of the Houston Perl Mongers group for input on the module. But thanks mostly go to Paul Archer who proposed the project and helped with the development.</p>
<p>Thanks to Josep Monés Teixidor for fixing the &quot;bInterfaceClass&quot; bug.</p>
<p>Thanks to Mike McCauley for support of &quot;usb_get_driver_np&quot; and &quot;usb_detach_kernel_driver_np&quot;.</p>
<p>Thanks to Vadim Mikhailov for fixing a compile problem with VC6 on Windows and then chipping in again for VS 2005 on Windows, and yet again to fix warnings on C99-compliant compilers.</p>
<p>Thanks to John R. Hogheruis for information about modifying the Inline parameters for compiling with Strawberry Perl on Windows.</p>
<p>Thanks to Tony Shadwick for helping me resolve a problem with bulk_read and interrupt_read.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2006-2013 Houston Perl Mongers</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
