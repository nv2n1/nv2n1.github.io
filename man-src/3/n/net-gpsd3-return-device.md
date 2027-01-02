---
title: "Net::GPSD3::Return::DEVICE(3)"
name: "net-gpsd3-return-device"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-gpsd3-return-device/"
description: "Net::GPSD3::Return::DEVICE – Net::GPSD3 Return DEVICE Object"
---

<p>Net::GPSD3::Return::DEVICE – Net::GPSD3 Return DEVICE Object</p>  <h2>DESCRIPTION</h2>
<p>Provides a Perl object interface to the DEVICE object returned by the GPSD daemon.</p> <h2>METHODS</h2> <h3>class</h3>
<p>Returns the object class</p> <h3>string</h3>
<p>Returns the JSON string</p> <h3>parent</h3>
<p>Return the parent Net::GPSD3 object</p> <h3>device</h3>
<p>Name the device for which the control bits are being reported, or for which they are to be applied. This attribute may be omitted only when there is exactly one subscribed channel.</p> <h3>driver</h3>
<p>GPSD's name for the device driver type. Won't be reported before gpsd has seen identifiable packets from the device.</p> <h3>subtype</h3>
<p>Whatever version information the device returned.</p> <h3>path</h3> <h3>native</h3>
<p>0 means NMEA mode and 1 means alternate mode (binary if it has one, for SiRF and Evermore chipsets in particular). Attempting to set this mode on a non-GPS device will yield an error.</p> <h3>activated</h3>
<p>Time the device was activated, or 0 if it is being closed.</p>
<p>Note: I expect this to change to either a boolean or a timestamp in the 3.5 protocol.</p> <h3>cycle</h3>
<p>Device cycle time in seconds.</p> <h3>mincycle</h3>
<p>Device minimum cycle time in seconds. Reported from ?CONFIGDEV when (and only when) the rate is switchable. It is read-only and not settable.</p> <h3>flags</h3>
<p>Bit vector of property flags. Currently defined flags are: describe packet types seen so far (GPS, RTCM2, RTCM3, AIS). Won't be reported if empty, e.g. before gpsd has seen identifiable packets from the device.</p> <h3>bps</h3>
<p>Device speed in bits per second.</p> <h3>parity</h3>
<p>N, O or E for no parity, odd, or even.</p> <h3>stopbits</h3>
<p>Stop bits (1 or 2).</p> <h2>BUGS</h2>
<p>Log on RT and Send to gpsd-dev email list</p> <h2>SUPPORT</h2>
<p>DavisNetworks.com supports all Perl applications including this package.</p>
<p>Try gpsd-dev email list</p> <h2>AUTHOR</h2>
<pre>  Michael R. Davis
  CPAN ID: MRDVT
  STOP, LLC
  domain=&gt;michaelrdavis,tld=&gt;com,account=&gt;perl
  http://www.stopllc.com/
</pre> <h2>COPYRIGHT</h2>
<p>This program is free software licensed under the...</p>

<pre>  The BSD License
</pre>
<p>The full text of the license can be found in the LICENSE file included with this module.</p> <h2>SEE ALSO</h2>
<p>Net::GPSD3</p>
