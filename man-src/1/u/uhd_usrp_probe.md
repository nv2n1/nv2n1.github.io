---

title: "uhd_usrp_probe(1)"
name: "uhd_usrp_probe"
section: "1"
letter: "u"
url: "/docs/linux/man/1-uhd_usrp_probe/"
description: "uhd_usrp_probe – USRP Hardware Driver Peripheral Report Utility"
---

<p>uhd_usrp_probe – USRP Hardware Driver Peripheral Report Utility</p> <h2>DESCRIPTION</h2>
<p>Report detailed information on UHD-supported Software Radio Peripherals attached by USB, network, or embedded configuration.</p>
<p>The UHD package is the universal hardware driver for Ettus Research products. The goal is to provide a host driver and API for current and future Ettus Research products. Users will be able to use the UHD driver standalone or with 3rd party applications.</p>
<p>Details include unit names, revision numbers, and available sensors on all attached USRP motherboards and daughterboards.</p> <h2>SYNOPSIS</h2>
<pre><code>uhd_usrp_probe [OPTIONS]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt>Device Address Arguments:</dt> 
<dd>--args <i>arg</i></dd> 
<dt>Print a complete property tree:</dt> 
<dd>--tree</dd> 
<dt>Query a string value from the properties tree:</dt> 
<dd>--string <i>arg</i></dd> 
<dt>Query an integer value from the properties tree:</dt> 
<dd>--int <i>arg</i></dd> 
<dt>Query a double value from the properties tree:</dt> 
<dd>--double <i>arg</i></dd> 
<dt>Spawn an interactive prompt to peek/poke registers on an RFNoC block:</dt> 
<dd>--interactive-reg-iface <i>arg</i></dd> 
<dt>Print the version string and exit:</dt> 
<dd>--version</dd> 
<dt>This help information:</dt> 
<dd>--help</dd>
</dl> <h2>IDENTIFYING USRP DEVICES</h2>
<p>Devices are addressed through key/value string pairs. These string pairs can be used to narrow down the search for a specific device or group of devices. Most UHD utility applications and examples have a --args parameter that takes a device address, where the device address is expressed as a delimited string. See the documentation in types/device_addr.hpp for reference.</p>
<p>Every device has several ways of identifying it on the host system.</p> <h3>Identifying by hardware identifier</h3>
<p>All USRP devices can be found through their hardware series identifier, which match to USRP devices as follows:</p>
<p>Argument | Device</p>
<p>type=usrp1 | USRP1</p>
<p>type=usrp2 | USRP2, USRP N200, USRP N210</p>
<p>type=b100 | USRP B100</p>
<p>type=b200 | USRP B200, USRP B210</p>
<p>type=e3x0 | USRP E310</p>
<p>type=x300 | USRP X300, USRP X310</p>

 <h3>Identifying by serial number</h3>
<p>All USRP devices are given a unique serial number, which can be used to identify a device as follows:</p>
<p>serial=12345678</p>
 <h3>Identifying by IP address</h3>
<p>USRP2, USRP N200, USRP N210, USRP X300, and USRP X310 devices connected to the host machine can all be found through their IP addresses, as follows:</p>
<p>addr=192.168.10.2</p>
 <h3>Identifying by name</h3>
<p>Users have the option of giving their USRP devices short names using the usrp_burn_mb_eeprom utility in lib/uhd/utils. Devices that have been given a name can be identified as follows:</p>
<p>name=foo</p>
 <h2>EXAMPLES</h2> <h3>Device discovery via command line</h3>
<p>Device address arguments can be supplied to narrow the scope of the search.</p>

<pre>uhd_usrp_probe --args=&quot;type=usrp1&quot;
-- OR --
uhd_usrp_probe --args=&quot;serial=12345678&quot;
</pre>
<dl> 
<dt>Find all devices available to this system:</dt> 
<dd>uhd_usrp_probe</dd>
</dl> <h2>SEE ALSO</h2>
<p>UHD documentation: <b>http://files.ettus.com/manual/</b></p>
<p>GR-UHD documentation: <b>http://gnuradio.org/doc/doxygen/page_uhd.html</b></p>
<p>Other UHD programs:</p>
<p><a href="/docs/linux/man/1-uhd_find_devices/">uhd_find_devices</a>(1)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Maitland Bottoms and Nicholas Corgan for the Debian project (but may be used by others).</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2010-2022 Ettus Research, A National Instruments Brand</p>
<p>This program is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
