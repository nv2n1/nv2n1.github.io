---
title: "usrpctl(1)"
name: "usrpctl"
section: "1"
letter: "u"
url: "/docs/linux/man/1-usrpctl/"
description: "usrpctl – USRP Hardware Driver Peripheral Configuration Tool"
---

<p>usrpctl – USRP Hardware Driver Peripheral Configuration Tool</p> <h2>DESCRIPTION</h2>
<p>Report detailed information on UHD-supported Software Radio Peripherals attached by USB, network, or embedded configuration. Allows update and configuration of attached devices.</p>
<p>The UHD package is the universal hardware driver for Ettus Research products. The goal is to provide a host driver and API for current and future Ettus Research products. Users will be able to use the UHD driver standalone or with 3rd party applications.</p>
<p>Details include unit names, revision numbers, and available sensors on all attached USRP motherboards and daughterboards.</p> <h2>SYNOPSIS</h2>
<pre><code>usrpctl [ID] COMMAND [OPTIONS]</code></pre><h2>ID</h2>
<p>ID is the optional device argument. It is used to define a set of USRP devices that COMMAND should be applied to. If ID is omitted COMMAND is applied to all reachable devices.</p>
<p>usrpctl understands the device args argument used by other UHD tools like uhd_find_devices.</p>
 <h2>COMMAND</h2>
<p>Is the action the tool is to take. Every command can be either applied to a single device or a group of devices. Commands that run on a group of devices repeat the command for every device.</p>
<p>- Single device commands: <br/> - config: Read/write configuration variables (e.g., IP address) <br/> - probe: reads extended information about the USRP - Multi device commands: <br/> - update: Update binaries (e.g., FPGA image) <br/> - reset: Reset the specified subcomponent(s) of the USRP <br/> - find: finds all available USRPs in this network</p>
 <h2>OPTIONS</h2>
<p>The options are not always mandatory. It depends on the given COMMAND.</p>
 <h2>find command</h2>
<p>The find command takes no further options. If ID is not given it scans the system for available, supported devices and prints a list of discovered devices. The print out is compatible to uhd_find_devices. ID can be used to narrow down the list of discovered devices.</p>
 <h2>probe command</h2>
<dl> 
<dt>Print a complete property tree:</dt> 
<dd>-tree</dd>
</dl>
<dl> 
<dt>The probe command can only be applied to a single device so make sure that</dt> 
<dd>ID identifies exactly one device. Without arguments it displays detailed information about the device such as name, serial, revision numbers, firmware version sensor information on attached motherboard and daughterboards.  </dd>
</dl> <h2>reset command</h2>
<dl> 
<dt>Reset MPM:</dt> 
<dd>-mpm</dd>
</dl>
<dl> 
<dt>The reset command resets specified subcomponents of a device. If ID is not</dt> 
<dd>given, it scans the system for available, supported devices and resets the specified subcomponent of all discovered devices.  </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt><b>usrpctl find</b></dt> 
<dd>find all supported devices</dd> 
<dt><b>usrpctl type=x300,product=X310 find</b></dt> 
<dd>find all x310 devices</dd> 
<dt><b>usrpctl name=my_usrp find</b></dt> 
<dd>find a device named my_usrp</dd> 
<dt><b>usrpctl addr=192.168.10.2 find</b></dt> 
<dd>find a device with the given IP.</dd> 
<dt><b>usrpctl addr=192.168.10.2 probe</b></dt> 
<dd>display device information for USRP with the given ID</dd> 
<dt><b>usprctl name=my_usrp probe -tree</b></dt> 
<dd>display property tree of device with the name my_usrp</dd> 
<dt><b>usrpctl addr=192.168.10.2 reset -mpm</b></dt> 
<dd>Resets MPM on the device with the given IP.</dd>
</dl> <h2>SEE ALSO</h2>
<p>UHD documentation: <b>http://files.ettus.com/manual/</b></p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2022 Ettus Research, A National Instruments Brand</p>
<p>This program is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
