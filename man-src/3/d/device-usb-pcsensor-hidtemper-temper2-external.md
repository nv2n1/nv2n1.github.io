---
title: "Device::USB::PCSensor::HidTEMPer::TEMPer2::External(3)"
name: "device-usb-pcsensor-hidtemper-temper2-external"
section: "3"
letter: "d"
url: "/docs/linux/man/3-device-usb-pcsensor-hidtemper-temper2-external/"
description: "Device::USB::PCSensor::HidTEMPer::TEMPer2::Internal – The HidTEMPer2 external sensor"
---

<p>Device::USB::PCSensor::HidTEMPer::TEMPer2::Internal – The HidTEMPer2 external sensor</p> <h2>VERSION</h2>
<p>Version 0.01</p> <h2>SYNOPSIS</h2>
<pre><code>None</code></pre><h2>DESCRIPTION</h2>
<p>This is the implementation of the HidTEMPer2 external sensor.</p> <h3>CONSTANTS</h3>
<ul> <li>MAX_TEMPERATURE <p>The highest temperature(120 degrees celsius) this sensor can detect.</p> </li> <li>MIN_TEMPERATURE <p>The lowest temperature(-40 degrees celsius) this sensor can detect.</p> </li>
</ul> <h3>METHODS</h3>
<dl> 
<dt>•</dt> 
<dd><b>celsius()</b> <p>Returns the current temperature from the device in celsius degrees.</p> </dd>
</dl> <h2>INHERIT METHODS FROM</h2>
<p>Device::USB::PCSensor::HidTEMPer::Sensor</p> <h2>DEPENDENCIES</h2>
<p>This module internally includes and takes use of the following packages:</p>

<pre>  use Device::USB::PCSensor::HidTEMPer::Sensor;
</pre>
<p>This module uses the strict and warning pragmas.</p> <h2>BUGS</h2>
<p>Please report any bugs or missing features using the CPAN RT tool.</p> <h2>FOR MORE INFORMATION</h2>
<p>None</p> <h2>AUTHOR</h2>
<p>Daniel Fahlgren</p>
<p>(Based on code by Magnus Sulland &lt; msulland@cpan.org &gt;)</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Thanks to Jean F. Delpech for the temperature fix that solves the problem with temperatures bellow 0 Celsius.</p>
<p>This code is inspired by Relavak's source code and the comments found at: http://relavak.wordpress.com/2009/10/17/ temper-temperature-sensor-linux-driver/</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright (c) 2010-2011 Magnus Sulland</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
