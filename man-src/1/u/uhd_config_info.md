---
title: "uhd_config_info(1)"
name: "uhd_config_info"
section: "1"
letter: "u"
url: "/docs/linux/man/1-uhd_config_info/"
description: "uhd_config_info – USRP Hardware Driver Build Configuration Info"
---

<p>uhd_config_info – USRP Hardware Driver Build Configuration Info</p> <h2>DESCRIPTION</h2>
<p>Print build information corresponding to this installation of the USRP Hardware Driver (UHD).</p>
<p>The UHD package is the universal hardware driver for Ettus Research products. The goal is to provide a host driver and API for current and future Ettus Research products. Users will be able to use the UHD driver standalone or with 3rd party applications.</p>
 <h2>SYNOPSIS</h2>
<pre><code>uhd_config_info [OPTIONS]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt>Print date this build was compiled:</dt> 
<dd>--boost-version</dd> 
<dt>Print Boost version used:</dt> 
<dd>--build-date</dd> 
<dt>Print C compiler used:</dt> 
<dd>--c-compiler</dd> 
<dt>Print C++ compiler used:</dt> 
<dd>--cxx-compiler</dd> 
<dt>Print C compile flags:</dt> 
<dd>--c-flags</dd> 
<dt>Print C++ compile flags:</dt> 
<dd>--cxx-flags</dd> 
<dt>Print UHD components included in this build (comma-delimited):</dt> 
<dd>--enabled-components</dd> 
<dt>Print default install prefix for this build:</dt> 
<dd>--install-prefix</dd> 
<dt>Print libusb version used</dt> 
<dd>--libusb-version</dd> 
<dt>Print all information listed above:</dt> 
<dd>--print-all</dd> 
<dt>Print UHD version:</dt> 
<dd>--version</dd> 
<dt>This help information:</dt> 
<dd>--help  </dd>
</dl> <h2>SEE ALSO</h2>
<p>UHD documentation: <b>http://files.ettus.com/manual/</b></p>
<p>GR-UHD documentation: <b>http://gnuradio.org/doc/doxygen/page_uhd.html</b></p>
 <h2>AUTHOR</h2>
<p>This manual page was written by Nicholas Corgan for the Debian project (but may be used by others).</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (c) 2015-2022 Ettus Research, A National Instruments Brand</p>
<p>This program is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
