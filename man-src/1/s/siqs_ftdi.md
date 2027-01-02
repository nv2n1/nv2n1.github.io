---
title: "siqs_ftdi(1)"
name: "siqs_ftdi"
section: "1"
letter: "s"
url: "/docs/linux/man/1-siqs_ftdi/"
description: "siqs_ftdi – Sdr IQ Server"
---

<p>siqs_ftdi – Sdr IQ Server</p> <h2>DESCRIPTION</h2>
<p>This program attempt to mimic the sdrxx server created by Moe WHEATLEY in order to provide SDR-IQ with a network interface compatible with that of more sophisticated radio from RFSPACE.</p>
<p>Alas the sdrxx server source code resulted unfeasible to port to Linux, but was invaluable as a reference.</p>
<p>A special mention deservers Ken N9VV that put his radio, Linux computer and Internet connection to my disposal in order to develop and test this software.</p>
<p>The application is compatible with the SDR-IP and NetSDR networked software defined radio receivers made by RFSPACE, Inc. of Atlanta, GA</p>
<p>Running with other receivers that have USB interfaces (such as the SDR-IQ) is made possible by the siqs_ftdi program.</p> <h2>SYNOPSIS</h2>
<p>siqs_ftdi</p><p>In order to run CuteSDR you have to remove from your system the standard Linux kernel FTDI driver; this is feasible at run time:</p><p>sudo rmmod usbserial ftdi_sio</p><p>Next check that the radio is correctly linked to the system:</p><p>lsusb</p><p>Bus 006 Device 002: ID 0403:6001 Future Technology Devices International, Ltd FT232 USB-Serial (UART) IC</p><p>If everything is fine, open a terminal window and start the server:</p><p>siqs_ftdi ------</p><p>------ SDR-IQ server for Cute SDR</p><p>------</p><p>------ libftdi version</p><p>------</p><p>------ (C) 2012, Ken N9VV &amp;&amp; Andrea IW0HDV</p><p>interfaces = 2:</p><p>lo - 127.0.0.1</p><p>eth0 - 192.168.10.1</p><p>SRXXX STARTED: size 56</p><p>Press q &lt;ENTER&gt; to exit.</p><p>Listening for TCP connections on port 50000 socket: 6</p><p>Last, run CuteSDR from another terminal window, and into the menu Setup-&gt;Network press "Find SDR" push button or manually insert the network data. The auto discovery proceudre works only if the CuteSDR and the server are placed on the same LAN (broadcast domain).</p><p>Please not that the server is not yet completed with all the features: e.g. the discovery messages is only partially supported.</p><h2>SEE ALSO</h2>
<p>CuteSDR (1)</p>
<p><b>http://groups.yahoo.com/group/CuteSDR/</b></p>
<p>or the rfspace web site: <b>http://www.rfspace.com/RFSPACE/CuteSDR.html</b></p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2012 Andrea Montefusco IW0HDV</p>
<p>This program is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program. If not, see &lt;http:www.gnu.org/licenses/&gt;.</p>
<p>On Debian systems, the complete text of the GNU General Public License can be found in `/usr/share/common-licenses/GPL-3'.</p>
