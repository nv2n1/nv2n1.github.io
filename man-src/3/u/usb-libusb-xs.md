---
title: "USB::LibUSB::XS(3)"
name: "usb-libusb-xs"
section: "3"
letter: "u"
url: "/docs/linux/man/3-usb-libusb-xs/"
description: "USB::LibUSB::XS – Raw XS bindings to the libusb-1.0 <http://libusb.info/> API."
---

<p>USB::LibUSB::XS – Raw XS bindings to the libusb-1.0 &lt;http://libusb.info/&gt; API.</p> <h2>SYNOPSIS</h2>
<pre><code>  # import all the constants and non-method subroutines
  use USB::LibUSB::XS;
  my ($rv, $ctx) = USB::LibUSB::XS-&gt;init();
  $ctx-&gt;set_debug(LIBUSB_LOG_LEVEL_WARNING);
 
  my ($vendor_id, $product_id) = (0x1234, 0x5678);
  my $handle = $ctx-&gt;open_device_with_vid_pid($vendor_id, $product_id);
  $rv = $handle-&gt;set_auto_detach_kernel_driver(1);
  $rv = $handle-&gt;claim_interface($interface);
  $rv = $handle-&gt;bulk_transfer_write($endpoint, "some data", $timeout);
  ($rv, my $data) = $handle-&gt;bulk_transfer_read($endpoint, $length, $timeout);</code></pre><h2>DESCRIPTION</h2>
<p>USB::LibUSB::XS provides the raw XS access to the libusb-1.0 API, which can then be used by modules like USB::LibUSB, which is a more user frienly interface.</p> <h2>METHODS/FUNCTIONS</h2>
<p>The following API is documented in the excellent libusb documentation &lt;http://libusb.sourceforge.net/api-1.0/&gt;.</p> <h3>Library initialization/deinitialization</h3>
<p>Implementation status: complete.</p>
<p><i>set_debug</i></p>

<pre> $ctx-&gt;set_debug(LIBUSB_LOG_LEVEL_DEBUG);
</pre>
<p><i>init</i></p>

<pre> my ($rv, $ctx) = USB::LibUSB::XS-&gt;init();
</pre>
<p><i>exit</i></p>

<pre> $ctx-&gt;exit();
</pre> <h3>Device handling and enumeration</h3>
<p>Implementation status: complete.</p>
<p><i>get_device_list</i></p>

<pre> my ($rv, @device_list) = $ctx-&gt;get_device_list();
</pre>
<p>@device_list contains USB::LibUSB::XS::Device objects.</p>
<p><i>get_bus_number</i></p>

<pre> my $bus_number = $dev-&gt;get_bus_number();
</pre>
<p><i>get_port_number</i></p>

<pre> my $port_number = $dev-&gt;get_port_number();
</pre>
<p><i>get_port_numbers</i></p>

<pre> my ($rv, @port_numbers) = $dev-&gt;get_port_numbers();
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

<pre> $dev = $dev-&gt;ref_device();
</pre>
<p><i>unref_device</i></p>

<pre> $dev-&gt;unref_device();
</pre>
<p><i>open</i></p>

<pre> my ($rv, $handle) = $dev-&gt;open();
</pre>
<p>Return a USB::LibUSB::XS::Device::Handle object in $handle if $rv is 0.</p>
<p><i>open_device_with_vid_pid</i></p>

<pre> my $handle = $ctx-&gt;open_device_with_vid_pid(0x1111, 0x2222);
</pre>
<p>Return undef on error.</p>
<p><i>close</i></p>

<pre> $handle-&gt;close();
</pre>
<p><i>get_device</i></p>

<pre> my $dev = $hanlde-&gt;get_device();
</pre>
<p><i>get_configuration</i></p>

<pre> my $config = $handle-&gt;get_configuration();
</pre>
<p><i>set_configuration</i></p>

<pre> my $rv = $handle-&gt;set_configuration($config);
</pre>
<p><i>claim_interface</i></p>

<pre> my $rv = $handle-&gt;claim_interface($interface_number);
</pre>
<p><i>release_interface</i></p>

<pre> my $rv = $handle-&gt;release_interface($interface_number);
</pre>
<p><i>set_interface_alt_setting</i></p>

<pre> my $rv = $handle-&gt;set_interface_alt_setting($interface_number, $alternate_setting);
</pre>
<p><i>clear_halt</i></p>

<pre> my $rv = $handle-&gt;clear_halt($endpoint);
</pre>
<p><i>reset_device</i></p>

<pre> my $rv = $handle-&gt;reset_device();
</pre>
<p><i>kernel_driver_active</i></p>

<pre> my $is_active = $handle-&gt;kernelt_driver_active($interface_number);
</pre>
<p><i>detach_kernel_driver</i></p>

<pre> my $rv = $handle-&gt;detach_kernel_driver($interface_number);
</pre>
<p><i>attach_kernel_driver</i></p>

<pre> my $rv = $handle-&gt;attach_kernel_driver($interface_number);
</pre>
<p><i>set_auto_detach_kernel_driver</i></p>

<pre> my $rv = $handle-&gt;set_auto_detach_kernel_driver($enable);
</pre> <h3>Miscellaneous</h3>
<p>Implementation status: complete.</p>
<p><i>libusb_has_capability</i></p>

<pre> my $has_cap = libusb_has_capability($capability);
</pre>
<p><i>libusb_error_name</i></p>

<pre> my $error_name = libusb_error_name($error_code);
</pre>
<p><i>libusb_get_version</i></p>

<pre> my $version_hash = libusb_get_version();
 my $major = $version_hash-&gt;{major};
</pre>
<p><i>libusb_setlocale</i></p>

<pre> my $rv = libusb_setlocale($locale);
</pre>
<p><i>libusb_strerror</i></p>

<pre> my $strerror = libusb_strerror($error_code);
</pre> <h3>USB descriptors</h3>
<p>Implementation status: complete.</p>
<p>All descriptors are returned as hash references.</p>
<p><i>get_device_descriptor</i></p>

<pre> my ($rv, $desc) = $dev-&gt;get_device_descriptor();
 my $iSerialNumber = $desc-&gt;{iSerialNumber};
</pre>
<p><i>get_active_config_descriptor</i></p>

<pre> my ($rv, $config) = $dev-&gt;get_active_config_descriptor($ctx);
 my $iConfiguration = $config-&gt;{iConfiguration};
</pre>
<p><i>get_config_descriptor</i></p>

<pre> my ($rv, $config) = $dev-&gt;get_config_descriptor($ctx, $config_index);
</pre>
<p><i>get_config_descriptor_by_value</i></p>

<pre> my ($rv, $config) = $dev-&gt;get_config_descriptor_by_value($ctx, $bConfigurationValue);
</pre>
<p><i>get_bos_descriptor</i></p>

<pre> my ($rv, $bos) = $handle-&gt;get_bos_descriptor($ctx);
</pre>
<p><i>get_string_descriptor_ascii</i></p>

<pre> my ($rv, $data) = $handle-&gt;get_string_descriptor_ascii($desc_index, $length);
</pre>
<p><i>get_descriptor</i></p>

<pre> my ($rv, $data) = $handle-&gt;get_descriptor($desc_type, $desc_index, $length);
</pre>
<p><i>get_string_descriptor</i></p>

<pre> my ($rv, $data) = $handle-&gt;get_string_descriptor($desc_index, $langid, $length);
</pre> <h3>Device hotplug event notification</h3>
<p>Implementation status: To be implemented.</p> <h3>Asynchronous device I/O</h3>
<p>Implementation status: To be implemented.</p> <h3>Polling and timing</h3>
<p>Implementation status: To be implemented.</p> <h3>Synchronous device I/O</h3>
<p>Implementation status: complete.</p>
<p>Timeouts are given in milliseconds.</p>
<p><i>control_transfer_write</i></p>

<pre> my $rv = $handle-&gt;control_transfer_write($bmRequestType, $bRequest, $wValue, $wIndex, $data, $timeout);
</pre>
<p><i>control_transfer_read</i></p>

<pre> my ($rv, $data) = $handle-&gt;control_transfer_read($bmRequestType, $bRequest, $wValue, $wIndex, $length, $timeout);
</pre>
<p><i>bulk_tranfer_write</i></p>

<pre> my $rv = $handle-&gt;bulk_transfer_write($endpoint, $data, $timeout);
</pre>
<p><i>bulk_transfer_read</i></p>

<pre> my ($rv, $data) = $handle-&gt;bulk_transfer_read($endpoint, $length, $timeout);
</pre>
<p><i>interrupt_transfer_write</i></p>

<pre> my $rv = $handle-&gt;interrupt_transfer_write($endpoint, $data, $timeout);
</pre>
<p><i>interrupt_transfer_read</i></p>

<pre> my ($rv, $data) = $handle-&gt;interrupt_transfer_read($endpoint, $length, $timeout);
</pre> <h2>REPORTING BUGS</h2>
<p>Please report bugs at &lt;https://github.com/lab-measurement/USB-LibUSB/issues&gt;.</p> <h2>CONTACT</h2>
<p>Feel free to contact us at the #labmeasurement channel on Freenode IRC.</p> <h2>AUTHOR</h2>
<p>Simon Reinhardt, &lt;simon.reinhardt@physik.uni-r.de&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2017 by Simon Reinhardt</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.24.0 or, at your option, any later version of Perl 5 you may have available.</p>
