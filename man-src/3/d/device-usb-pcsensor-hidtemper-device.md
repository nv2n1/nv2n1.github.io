---
title: "Device::USB::PCSensor::HidTEMPer::Device(3)"
name: "device-usb-pcsensor-hidtemper-device"
section: "3"
letter: "d"
url: "/docs/linux/man/3-device-usb-pcsensor-hidtemper-device/"
description: "Device::USB::PCSensor::HidTEMPer::Device – Generic device class"
---

<p>Device::USB::PCSensor::HidTEMPer::Device – Generic device class</p> <h2>VERSION</h2>
<p>Version 0.02</p> <h2>SYNOPSIS</h2>
<pre><code>None</code></pre><h2>DESCRIPTION</h2>
<p>This module contains a generic class that all HidTEMPer devices should inherit from, thereby keeping the implemented methods consistent and making it possible to use the same code to contact every supported device.</p> <h3>CONSTANTS</h3>
<dl> 
<dt>•</dt> 
<dd>CONNECTION_TIMEOUT <p>USB communication timeout, specified in milliseconds.</p> </dd>
</dl> <h3>METHODS</h3>
<ul> <li>new( $usb_device ) <p>Creates a new generic Device object.</p> </li> <li><b>identifier()</b> <p>This method is used to acquire the numerical value representing the device type identifier.</p> </li> <li><b>internal()</b> <p>Returns the corresponding Sensor object representing the internal sensor connected to the device. If the device does not have an internal sensor undef is returned.</p> </li> <li><b>external()</b> <p>Returns the corresponding Sensor object representing the external sensor connected to the device. If the device does not have an external sensor undef is returned.</p> </li> <li><b>init()</b> <p>Empty method that should be implemented in order to be able to initialize a object instance.</p> </li>
</ul> <h2>DEPENDENCIES</h2>
<p>This module internally includes and takes use of the following packages:</p>

<pre>  use Carp;
  use Device::USB;
  use Device::USB::Device;
</pre>
<p>This module uses the strict and warning pragmas.</p> <h2>BUGS</h2>
<p>Please report any bugs or missing features using the CPAN RT tool.</p> <h2>FOR MORE INFORMATION</h2>
<p>None</p> <h2>AUTHOR</h2>
<p>Magnus Sulland &lt; msulland@cpan.org &gt;</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>None</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright (c) 2010-2011 Magnus Sulland</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
