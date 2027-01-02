---
title: "Device::USB::PCSensor::HidTEMPer(3)"
name: "device-usb-pcsensor-hidtemper"
section: "3"
letter: "d"
url: "/docs/linux/man/3-device-usb-pcsensor-hidtemper/"
description: "Device::USB::PCSensor::HidTEMPer – Device overview"
---

<p>Device::USB::PCSensor::HidTEMPer – Device overview</p> <h2>VERSION</h2>
<p>Version 0.04</p> <h2>SYNOPSIS</h2>
<p>Shared code:</p><pre><code>  use Device::USB::PCSensor::HidTEMPer;
  my $pcsensor = Device::USB::PCSensor::HidTEMPer-&gt;new();</code></pre><p>Single-device systems:</p><pre><code>  my $device = $pcsensor-&gt;device();
  print $device-&gt;external()-&gt;fahrenheit() if defined $device-&gt;external();</code></pre><p>Multi-device systems:</p><pre><code>  my @devices = $pcsensor-&gt;list_devices();
  foreach my $device ( @devices ){
    print $device-&gt;internal()-&gt;celsius() if defined $device-&gt;internal();
  }</code></pre><h2>DESCRIPTION</h2>
<p>This module is a simplified interface to the HidTEMPer thermometers created by PCSensor. It hides any problems recognizing the correct objects to initialize and the dependency on Device::USB. Use of the connected thermometers can be done by either creating a array of objects if multiple devices are connected, or the function <b>device()</b> if only one device is present.</p>
<p>One example of its usage can be found in the Linux Journal August 2010, &quot;Cool Projects edition&quot; page 32-34.</p> <h3>CONSTANTS</h3>
<p>The following constants are declared</p>
<ul> <li>PRODUCT_ID <p>Contains the hex value of the product id on the usb chip, in this case 0x660c</p> </li> <li>VENDOR_ID <p>Contains the hex value representing the manufacturer of the chip, in this case &quot;Tenx Technology, Inc.&quot;</p> </li> <li>SUPPORTED_DEVICES <p>Contains the mapping between name and identifiers for all supported thermometers.</p>  <pre> Hex value   Product         Internal sensor    External sensor
 0x5b        HidTEMPerNTC    Yes                Yes
 0x58        HidTEMPer       Yes                No
 0x59        HidTEMPer2      Yes                Yes
    </pre> </li>
</ul> <h3>METHODS</h3>
<ul> <li><b>new()</b> <p>Initialize the system, and the USB-connection to be used.</p> </li> <li><b>device()</b> <p>Return a single thermometer instance. ONLY to be used in systems using a single thermometer device. Returns undef if no devices was found.</p> </li> <li><b>list_devices()</b> <p>Returns an array of recognized thermometer instances if an array value is expected, otherwise it returns a scalar with the number of devices found.</p> </li>
</ul> <h2>DEPENDENCIES</h2>
<p>This module internally includes and takes use of the following packages:</p>

<pre> use Device::USB;
 use Device::USB::PCSensor::HidTEMPer::Device;
 use Device::USB::PCSensor::HidTEMPer::NTC;
 use Device::USB::PCSensor::HidTEMPer::TEMPer;
 use Device::USB::PCSensor::HidTEMPer::TEMPer2;
</pre>
<p>This module uses the strict and warning pragmas.</p> <h2>BUGS</h2>
<p>Please report any bugs or missing features using the CPAN RT tool.</p> <h2>FOR MORE INFORMATION</h2>
<p>None</p> <h2>AUTHOR</h2>
<p>Magnus Sulland &lt; msulland@cpan.org &gt;</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Thanks to Elan Ruusamäe for fixing some compatibility issues with perl 5.8.</p>
<p>Thanks to Daniel Fahlgren for adding the TEMPer2 device.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright (c) 2010-2011 Magnus Sulland</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>POD ERRORS</h2>
<p>Hey! <b>The above document had some coding errors, which are explained below:</b></p>
<dl> 
<dt>Around line 205:</dt> 
<dd>Non-ASCII character seen before =encoding in 'Ruusamäe'. Assuming UTF-8</dd>
</dl>
