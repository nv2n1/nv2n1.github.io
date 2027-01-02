---
title: "Device::USB::PCSensor::HidTEMPer::TEMPer2(3)"
name: "device-usb-pcsensor-hidtemper-temper2"
section: "3"
letter: "d"
url: "/docs/linux/man/3-device-usb-pcsensor-hidtemper-temper2/"
description: "Device::USB::PCSensor::HidTEMPer::TEMPer2 – The HidTEMPer2 thermometer"
---

<p>Device::USB::PCSensor::HidTEMPer::TEMPer2 – The HidTEMPer2 thermometer</p> <h2>VERSION</h2>
<p>Version 0.01</p> <h2>SYNOPSIS</h2>
<pre><code>None</code></pre><h2>DESCRIPTION</h2>
<p>This is the implementation of the HidTEMPer2 thermometer that has both one internal and one external sensor measuring the temperature.</p> <h3>CONSTANTS</h3>
<p>None</p> <h3>METHODS</h3>
<dl> 
<dt>•</dt> 
<dd><b>init()</b> <p>Initialize the device, connects the sensors and makes the object ready for use.</p> </dd>
</dl> <h2>INHERIT METHODS FROM</h2>
<p>Device::USB::PCSensor::HidTEMPer::Device</p> <h2>DEPENDENCIES</h2>
<p>This module internally includes and takes use of the following packages:</p>

<pre>  use Device::USB::PCSensor::HidTEMPer::Device;
  use Device::USB::PCSensor::HidTEMPer::TEMPer2::Internal;
  use Device::USB::PCSensor::HidTEMPer::TEMPer2::External;
</pre>
<p>This module uses the strict and warning pragmas.</p> <h2>BUGS</h2>
<p>Please report any bugs or missing features using the CPAN RT tool.</p> <h2>FOR MORE INFORMATION</h2>
<p>None</p> <h2>AUTHOR</h2>
<p>Daniel Fahlgren</p>
<p>(Based on code by Magnus Sulland &lt; msulland@cpan.org &gt;)</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Thanks to Jeremy G for the fix on initializing the device configuration.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright (c) 2010-2011 Magnus Sulland</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
