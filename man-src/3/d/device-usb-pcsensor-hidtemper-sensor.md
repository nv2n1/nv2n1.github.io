---
title: "Device::USB::PCSensor::HidTEMPer::Sensor(3)"
name: "device-usb-pcsensor-hidtemper-sensor"
section: "3"
letter: "d"
url: "/docs/linux/man/3-device-usb-pcsensor-hidtemper-sensor/"
description: "Device::USB::PCSensor::HidTEMPer::Sensor – Generic sensor class"
---

<p>Device::USB::PCSensor::HidTEMPer::Sensor – Generic sensor class</p> <h2>VERSION</h2>
<p>Version 0.0301</p> <h2>SYNOPSIS</h2>
<pre><code>None</code></pre><h2>DESCRIPTION</h2>
<p>This module contains a generic class that all HidTEMPer sensors should inherit from keeping the implemented methods consistent, and making it possible to use the same code to contact every supported device.</p> <h3>CONSTANTS</h3>
<ul> <li>MAX_TEMPERATURE <p>The highest temperature(Celsius) this sensor can detect.</p> </li> <li>MIN_TEMPERATURE <p>The lowest temperature(Celsius) this sensor can detect.</p> </li>
</ul> <h3>METHODS</h3>
<ul> <li>new( $device ) <p>Generic initializing method, creating a sensor object.</p> <p>Input parameter</p> <p>$device = A pre-initialized Device::USB::PCSensor::HidTEMPer::Device that the sensor is connected to. This device will be used to handle communication.</p> </li> <li><b>fahrenheit()</b> <p>Reads the current temperature and returns the corresponding value in fahrenheit degrees.</p> </li> <li><b>max()</b> <p>Returns the highest temperature(Celsius) the sensor can detect.</p> </li> <li><b>min()</b> <p>Returns the lowest temperature(Celsius) the sensor can detect.</p> </li> <li><b>celsius()</b> <p>Empty method that should be implemented in each sensor, returing the current degrees in celsius.</p> </li>
</ul> <h2>DEPENDENCIES</h2>
<p>This module internally includes and takes use of the following packages:</p>

<pre>  use Scalar::Util qw/ weaken /;
</pre>
<p>This module uses the strict and warning pragmas.</p> <h2>BUGS</h2>
<p>Please report any bugs or missing features using the CPAN RT tool.</p> <h2>FOR MORE INFORMATION</h2>
<p>None</p> <h2>AUTHOR</h2>
<p>Magnus Sulland &lt; msulland@cpan.org &gt;</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Thanks to Elan Ruusamäe for fixing some compatibility issues with perl 5.8</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright (c) 2010-2011 Magnus Sulland</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>POD ERRORS</h2>
<p>Hey! <b>The above document had some coding errors, which are explained below:</b></p>
<dl> 
<dt>Around line 157:</dt> 
<dd>Non-ASCII character seen before =encoding in 'Ruusamäe'. Assuming UTF-8</dd>
</dl>
