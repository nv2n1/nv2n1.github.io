---
title: "USB::LibUSB(3)"
name: "usb-libusb"
section: "3"
letter: "u"
url: "/docs/linux/man/3-usb-libusb/"
description: "USB::LibUSB – Perl interface to the libusb-1.0 API."
---

<p>USB::LibUSB – Perl interface to the libusb-1.0 API.</p> <h2>SYNOPSIS</h2>
<pre><code> use USB::LibUSB;
 #
 # simple program to list all devices on the USB
 #
 
 my $ctx = USB::LibUSB-&gt;init();
 my @devices = $ctx-&gt;get_device_list();
 
 for my $dev (@devices) {
     my $bus_number = $dev-&gt;get_bus_number();
     my $device_address = $dev-&gt;get_device_address();
     my $desc = $dev-&gt;get_device_descriptor();
     my $idVendor = $desc-&gt;{idVendor};
     my $idProduct = $desc-&gt;{idProduct};
     
     printf("Bus %03d Device %03d: ID %04x:%04x\n", $bus_number,
            $device_address, $idVendor, $idProduct);
 }
    
 #
 # Synchronous bulk transfers
 #
 my $ctx = USB::LibUSB-&gt;init();
 my $handle = $ctx-&gt;open_device_with_vid_pid(0x1111, 0x2222);
 $handle-&gt;set_auto_detach_kernel_driver(1); # Linux only
 # We want to use interface 0
 $handle-&gt;claim_interface(0);
 $handle-&gt;bulk_transfer_write($endpoint, $data, $timeout);
 my $data = $handle-&gt;bulk_transfer_read($endpoint, $length, $timeout);</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a Perl interface to the libusb-1.0 API. It provides access to most basic libusb functionality including read-out of device descriptors and synchronous device I/O.</p>
<p>Staying as close as possible to the libusb-1.0 API, this module adds convenient error handling and additional high-level functionality (e.g. device discovery with vid, pid and serial number). Easy to build more functionality without knowing about XS.</p> <h2>INSTALLATION</h2> <h3>Prerequisites</h3>
<p><i>Linux/UNIX</i></p>
<p>This requires libusb (&gt;= 1.0.17) development files and pkg-config installed.</p>
<p>On Debian like <b>Linux</b>:</p>

<pre> $ apt-get install libusb-1.0-0-dev pkg-config
</pre>
<p>On Cygwin &lt;https://www.cygwin.com/&gt; you need the pkg-config, libusb1.0-devel and libcrypt-devel packages.</p>
<p><i>Windows</i></p>
<p>On Windows you have to manually download the libusb binaries from &lt;http://libusb.info&gt; and extract them somewhere.</p>
<p>Assuming that the location of the extracted libusb folder is <i>C:\Users\simon\libusb-1.0</i>, you need to set the &quot;USB_LIBUSB_INCLUDE&quot; and &quot;USB_LIBUSB_LIB&quot; environment variables as follows:</p>

<pre> &gt; SET USB_LIBUSB_INCLUDE=-IC:\Users\simon\libusb-1.0\include\libusb-1.0
 &gt; SET USB_LIBUSB_LIB=-lC:\Users\simon\libusb-1.0\MinGW64\dll\libusb-1.0.dll.a
</pre>
<p>You will also need to add</p>

<pre> C:\Users\simon\libusb-1.0\MinGW64\dll
</pre>
<p>to the <b>Path</b> environment variable.</p>
<p>For StrawberryPerl, version 5.26 or newer is required (see &lt;https://rt.cpan.org/Public/Bug/Display.html?id=121219&gt;).</p>
<p>Driver Installation</p>
<p>On Windows you need an additional driver to use a device with libusb. See the Windows &lt;https://github.com/libusb/libusb/wiki/Windows&gt; section in the libusb wiki.</p> <h3>Building USB::LibUSB</h3>
<p>The rest of the installation can be done by a CPAN client like cpanm:</p>

<pre> $ cpanm USB::LibUSB
</pre> <h2>METHODS/FUNCTIONS</h2> <h3>Library initialization/deinitialization</h3>
<p><i>set_debug</i></p>

<pre> $ctx-&gt;set_debug(LIBUSB_LOG_LEVEL_DEBUG);
</pre>
<p><i>init</i></p>

<pre> my $ctx = USB::LibUSB-&gt;init();
</pre>
<p><i>exit</i></p>

<pre> $ctx-&gt;exit();
</pre>
<p><i>last_retval</i></p>

<pre> my $retval = $ctx-&gt;last_retval();
</pre>
<p>Get return value of last called libusb function.</p> <h3>Device handling and enumeration</h3>
<p><i>get_device_list</i></p>

<pre> my @device_list = $ctx-&gt;get_device_list();
</pre>
<p>Returned elements are USB::LibUSB::Device objects.</p>
<p><i>get_bus_number</i></p>

<pre> my $bus_number = $dev-&gt;get_bus_number();
</pre>
<p><i>get_port_number</i></p>

<pre> my $port_number = $dev-&gt;get_port_number();
</pre>
<p><i>get_port_numbers</i></p>

<pre> my @port_numbers = $dev-&gt;get_port_numbers();
</pre>
<p><i>get_parent</i></p>

<pre> my $parent_dev = $dev-&gt;get_parent();
</pre>
<p><i>get_device_address</i></p>

<pre> my $address = $dev-&gt;get_device_address();
</pre>
<p><i>get_device_speed</i></p>

<pre> my $speed = $dev-&gt;get_device_speed();
</pre>
<p><i>get_max_packet_size</i></p>

<pre> my $size = $dev-&gt;get_max_packet_size($endpoint);
</pre>
<p><i>get_max_iso_packet_size</i></p>

<pre> my $size = $dev-&gt;get_max_iso_packet_size($endpoint);
</pre>
<p><i>ref_device</i></p>

<pre> $dev-&gt;ref_device();
</pre>
<p><i>unref_device</i></p>

<pre> $dev-&gt;unref_device();
</pre>
<p><i>open</i></p>

<pre> my $handle = $dev-&gt;open();
</pre>
<p>Return a USB::LibUSB::Device::Handle object.</p>
<p><i>open_device_with_vid_pid</i></p>

<pre> my $handle = $ctx-&gt;open_device_with_vid_pid(0x1111, 0x2222);
</pre>
<p>Return a USB::LibUSB::Device::Handle object. If the vid:pid combination is not unique, return the first device which is found.</p>
<p><i>open_device_with_vid_pid_unique</i></p>

<pre> my $handle = $ctx-&gt;open_device_with_vid_pid_unique(0x1111, 0x2222);
</pre>
<p>Like &quot;open_device_with_vid_pid&quot;, but croak in case of multiple devices with this vid:pid combination.</p>
<p><i>open_device_with_vid_pid_serial</i></p>

<pre> my $handle = $ctx-&gt;open_device_with_vid_pid_serial(0x0957, 0x0607, &quot;MY47000419&quot;);
</pre>
<p>Like &quot;open_device_with_vid_pid&quot;, but also requires a serial number.</p>
<p><i>close</i></p>

<pre> $handle-&gt;close();
</pre>
<p><i>get_device</i></p>

<pre> my $dev = $handle-&gt;get_device();
</pre>
<p><i>get_configuration</i></p>

<pre> my $config = $handle-&gt;get_configuration();
</pre>
<p><i>set_configuration</i></p>

<pre> $handle-&gt;set_configuration($config);
</pre>
<p><i>claim_interface</i></p>

<pre> $handle-&gt;claim_interface($interface_number);
</pre>
<p><i>release_interface</i></p>

<pre> $handle-&gt;release_interface($interface_number);
</pre>
<p><i>set_interface_alt_setting</i></p>

<pre> $handle-&gt;set_interface_alt_setting($interface_number, $alternate_setting);
</pre>
<p><i>clear_halt</i></p>

<pre> $handle-&gt;clear_halt($endpoint);
</pre>
<p><i>reset_device</i></p>

<pre> $handle-&gt;reset_device();
</pre>
<p><i>kernel_driver_active</i></p>

<pre> my $is_active = $handle-&gt;kernelt_driver_active($interface_number);
</pre>
<p><i>detach_kernel_driver</i></p>

<pre> $handle-&gt;detach_kernel_driver($interface_number);
</pre>
<p><i>attach_kernel_driver</i></p>

<pre> $handle-&gt;attach_kernel_driver($interface_number);
</pre>
<p><i>set_auto_detach_kernel_driver</i></p>

<pre> $handle-&gt;set_auto_detach_kernel_driver($enable);
</pre>
<p>Throws exception on Windows and Darwin.</p> <h3>Miscellaneous</h3>
<p><i>libusb_has_capability</i></p>

<pre> my $has_cap = libusb_has_capability($capability);
</pre>
<p><i>libusb_error_name</i></p>

<pre> my $error_name = libusb_error_name($error_code);
</pre>
<p><i>libusb_get_version</i></p>

<pre> my $version_hash = libusb_get_version();
</pre>
<p>Return hashref $version_hash with the following keys:</p>
<dl> 
<dt>major</dt> 
 
<dt>minor</dt> 
 
<dt>micro</dt> 
 
<dt>nano</dt> 
 
<dt>rc</dt> 

</dl>
<p><i>libusb_setlocale</i></p>

<pre> my $rv = libusb_setlocale($locale);
</pre>
<p><i>libusb_strerror</i></p>

<pre> my $strerror = libusb_strerror($error_code);
</pre> <h3>USB descriptors</h3>
<p>All descriptors are returned as hash references.</p>
<p><i>get_device_descriptor</i></p>

<pre> my $desc = $dev-&gt;get_device_descriptor();
</pre>
<p>Return hashref $desc with the following keys</p>
<dl> 
<dt>bLength</dt> 
 
<dt>bDescriptorType</dt> 
 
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
<p>All keys hold a scalar value.</p>
<p><i>get_active_config_descriptor</i></p>

<pre> my $config = $dev-&gt;get_active_config_descriptor();
</pre>
<p>Return hashref $config with the following keys:</p>
<dl> 
<dt>bLength</dt> 
 
<dt>bDescriptorType</dt> 
 
<dt>wTotalLength</dt> 
 
<dt>bNumInterfaces</dt> 
 
<dt>bConfigurationValue</dt> 
 
<dt>iConfiguration</dt> 
 
<dt>bmAttributes</dt> 
 
<dt>MaxPower</dt> 
 
<dt>interface</dt> 
 
<dt>extra</dt> 

</dl>
<p>With the exception of <b>interface</b>, all values are scalars. <b>interface</b> holds an arrayref of bNumInterfaces interface descriptors. Each interface consists of an array of alternate settings. These are hashrefs with the following keys:</p>
<dl> 
<dt>bLength</dt> 
 
<dt>bDescriptorType</dt> 
 
<dt>bInterfaceNumber</dt> 
 
<dt>bAlternateSetting</dt> 
 
<dt>bNumEndpoints</dt> 
 
<dt>bInterfaceClass</dt> 
 
<dt>bInterfaceSubClass</dt> 
 
<dt>bInterfaceProtocol</dt> 
 
<dt>iInterface</dt> 
 
<dt>endpoint</dt> 
 
<dt>extra</dt> 

</dl>
<p>With the exception of <b>endpoint</b>, all values are scalars. <b>endpoint</b> holds an arrayref of endpoint descriptors. These are hashrefs with the following keys:</p>
<dl> 
<dt>bLength</dt> 
 
<dt>bDescriptorType</dt> 
 
<dt>bEndpointAddress</dt> 
 
<dt>bmAttributes</dt> 
 
<dt>wMaxPacketSize</dt> 
 
<dt>bInterval</dt> 
 
<dt>bRefresh</dt> 
 
<dt>bSynchAddress</dt> 
 
<dt>extra</dt> 

</dl>
<p>All values are scalars. If the endpoint supports USB 3.0 SuperSpeed, the hashref will contain an additional key &quot;superspeed&quot; which holds a SuperSpeed Endpoint Companion descriptor with the following keys:</p>
<dl> 
<dt>bLength</dt> 
 
<dt>bDescriptorType</dt> 
 
<dt>bMaxBurst</dt> 
 
<dt>bmAttributes</dt> 
 
<dt>wBytesPerInterval</dt> 

</dl>
<p>Example</p>
<p>Dump $config with YAML::XS:</p>

<pre> use YAML::XS;
 print Dump($config);
</pre>
<p>For a <b>Linux Foundation 3.0 root hub</b>:</p>

<pre> ---
 MaxPower: 0
 bConfigurationValue: 1
 bDescriptorType: 2
 bLength: 9
 bNumInterfaces: 1
 bmAttributes: 224
 extra: ~
 iConfiguration: 0
 interface:
 - - bAlternateSetting: 0
     bDescriptorType: 4
     bInterfaceClass: 9
     bInterfaceNumber: 0
     bInterfaceProtocol: 0
     bInterfaceSubClass: 0
     bLength: 9
     bNumEndpoints: 1
     endpoint:
     - bDescriptorType: 5
       bEndpointAddress: 129
       bInterval: 12
       bLength: 7
       bRefresh: 0
       bSynchAddress: 0
       bmAttributes: 3
       extra: &quot;\x060\0\0\x02\0&quot;
       ss_endpoint_companion:
         bDescriptorType: 48
         bLength: 6
         bMaxBurst: 0
         bmAttributes: 0
         wBytesPerInterval: 2
       wMaxPacketSize: 4
     extra: ~
     iInterface: 0
 wTotalLength: 31
</pre>
<p><i>get_config_descriptor</i></p>

<pre> my $config = $dev-&gt;get_config_descriptor($config_index);
</pre>
<p>Return config descriptor as hashref.</p>
<p><i>get_config_descriptor_by_value</i></p>

<pre> my $config = $dev-&gt;get_config_descriptor_by_value($bConfigurationValue);
</pre>
<p>Return config descriptor as hashref.</p>
<p><i>get_bos_descriptor</i></p>

<pre> my $bos = $handle-&gt;get_bos_descriptor();
</pre>
<p>Return BOS descriptor as hashref with the following keys:</p>
<dl> 
<dt>bLength</dt> 
 
<dt>bDescriptorType</dt> 
 
<dt>wTotalLength</dt> 
 
<dt>bNumDeviceCaps</dt> 
 
<dt>dev_capability</dt> 

</dl>
<p>&quot;dev_capability&quot; holds an arrayref of BOS Device Capability descriptors. They have the following keys:</p>
<dl> 
<dt>bLength</dt> 
 
<dt>bDescriptorType</dt> 
 
<dt>bDevCapabilityType</dt> 
 
<dt>dev_capability_data</dt> 

</dl>
<p>Additional parsing of the capability data is performed if &quot;bDevCapabilityType&quot; has one of the following values:</p>
<dl> 
<dt>LIBUSB_BT_USB_2_0_EXTENSION</dt> 
<dd>The hashref will contain a key &quot;usb_2_0_extension&quot;.</dd> 
<dt>LIBUSB_BT_SS_USB_DEVICE_CAPABILITY</dt> 
<dd>The hashref will contain a key &quot;ss_usb_device_capability&quot;.</dd> 
<dt>LIBUSB_BT_CONTAINER_ID</dt> 
<dd>The hashref will contain a key &quot;container_id&quot;.</dd>
</dl>
<p>Example</p>
<p>Dump $bos with YAML::XS:</p>

<pre> use YAML::XS;
 print Dump($bos);
</pre>
<p>For a <b>Linux Foundation 3.0 root hub</b>:</p>

<pre> bDescriptorType: 15
 bLength: 5
 bNumDeviceCaps: 1
 dev_capability:
 - bDescriptorType: 16
   bDevCapabilityType: 3
   bLength: 10
   dev_capability_data: &quot;\x02\b\0\x03\0\0\0&quot;
   ss_usb_device_capability:
     bDescriptorType: 16
     bDevCapabilityType: 3
     bFunctionalitySupport: 3
     bLength: 10
     bU1DevExitLat: 0
     bU2DevExitLat: 0
     bmAttributes: 2
     wSpeedSupported: 8
 wTotalLength: 15
</pre>
<p><i>get_string_descriptor_ascii</i></p>

<pre> my $data = $handle-&gt;get_string_descriptor_ascii($desc_index, $length);
</pre>
<p><i>get_descriptor</i></p>

<pre> my $data = $handle-&gt;get_descriptor($desc_type, $desc_index, $length);
</pre>
<p><i>get_string_descriptor</i></p>

<pre> my $data = $handle-&gt;get_string_descriptor($desc_index, $langid, $length);
</pre> <h3>Device hotplug event notification</h3>
<p>To be implemented.</p> <h3>Asynchronous device I/O</h3>
<p>To be implemented.</p> <h3>Polling and timing</h3>
<p>To be implemented.</p> <h3>Synchronous device I/O</h3>
<p><i>control_transfer_write</i></p>

<pre> $handle-&gt;control_transfer_write($bmRequestType, $bRequest, $wValue, $wIndex, $data, $timeout);
</pre>
<p><i>control_transfer_read</i></p>

<pre> my $data = $handle-&gt;control_transfer_read($bmRequestType, $bRequest, $wValue, $wIndex, $length, $timeout);
</pre>
<p><i>bulk_tranfer_write</i></p>

<pre> my $transferred = $handle-&gt;bulk_transfer_write($endpoint, $data, $timeout);
</pre>
<p><i>bulk_transfer_read</i></p>

<pre> my $data = $handle-&gt;bulk_transfer_read($endpoint, $length, $timeout);
</pre>
<p><i>interrupt_transfer_write</i></p>

<pre> my $transferred = $handle-&gt;interrupt_transfer_write($endpoint, $data, $timeout);
</pre>
<p><i>interrupt_transfer_read</i></p>

<pre> my $data = $handle-&gt;interrupt_transfer_read($endpoint, $length, $timeout);
</pre> <h2>REPORTING BUGS</h2>
<p>Please report bugs at &lt;https://github.com/lab-measurement/USB-LibUSB/issues&gt;.</p> <h2>CONTACT</h2>
<p>Feel free to contact us at the #labmeasurement channel on Freenode IRC.</p> <h2>AUTHOR</h2>
<p>Simon Reinhardt, &lt;simon.reinhardt@physik.uni-r.de&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2017 by Simon Reinhardt</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.24.0 or, at your option, any later version of Perl 5 you may have available.</p>
