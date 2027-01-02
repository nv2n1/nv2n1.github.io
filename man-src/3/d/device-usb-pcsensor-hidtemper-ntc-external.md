---
title: "Device::USB::PCSensor::HidTEMPer::NTC::External(3)"
name: "device-usb-pcsensor-hidtemper-ntc-external"
section: "3"
letter: "d"
url: "/docs/linux/man/3-device-usb-pcsensor-hidtemper-ntc-external/"
description: "Device::USB::PCSensor::HidTEMPer::NTC::Internal – The HidTEMPerNTC external sensor"
---

<p>Device::USB::PCSensor::HidTEMPer::NTC::Internal – The HidTEMPerNTC external sensor</p> <h2>VERSION</h2>
<p>Version 0.02</p> <h2>SYNOPSIS</h2>
<pre><code>None</code></pre><h2>DESCRIPTION</h2>
<p>This is the implementation of the HidTEMPerNTC external sensor.</p> <h3>CONSTANTS</h3>
<ul> <li>MAX_TEMPERATURE <p>The highest temperature(150 degrees celsius) this sensor can detect.</p> </li> <li>MIN_TEMPERATURE <p>The lowest temperature(-50 degrees celsius) this sensor can detect.</p> </li> <li>INITIAL_GAIN <p>The initial gain value used to calculate voltage returned</p> </li> <li>CALIBRATION_VALUES <p>Values used to calculate Volt7705Calibration</p> </li>
</ul> <h3>METHODS</h3>
<ul> <li><b>new()</b> <p>Returns a new External sensor object.</p> </li> <li><b>celsius()</b> <p>Returns the current temperature from the device in celsius degrees.</p> <p>The formula used to calculate value based on a calibrated key value is created using the Eureqa tool from Cornell Computational Synthesis Lab, http://ccsl.mae.cornell.edu/eureqa.</p> <p>Resulting in the use of this formula instead of the provided number list: f(y)=66.7348/(66.7275/(67.8088 - 9.70353*log(0.000251309 + y*y)) - 0.21651)</p> <p>If you find another formula that is more accurate please drop me a line. The data used can be found in the source code of this file.</p> </li>
</ul> <h2>INHERIT METHODS FROM</h2>
<p>Device::USB::PCSensor::HidTEMPer::Sensor</p> <h2>DEPENDENCIES</h2>
<p>This module internally includes and takes use of the following packages:</p>

<pre>  use Carp;
  use Time::HiRes qw / sleep /;
  use Device::USB::PCSensor::HidTEMPer::Sensor;
</pre>
<p>This module uses the strict and warning pragmas.</p> <h2>BUGS</h2>
<p>Please report any bugs or missing features using the CPAN RT tool.</p> <h2>FOR MORE INFORMATION</h2>
<p>None</p> <h2>AUTHOR</h2>
<p>Magnus Sulland &lt; msulland@cpan.org &gt;</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>This code includes findings done by Robin B. Jensen, http://www.drunkardswalk.dk, when converting the received hex values into volt.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright (c) 2010-2011 Magnus Sulland</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
