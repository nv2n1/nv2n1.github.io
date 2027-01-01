---
title: "uhd_image_loader(1)"
name: "uhd_image_loader"
section: "1"
letter: "u"
url: "/docs/linux/man/1-uhd_image_loader/"
description: "uhd_image_loader – UHD Image Loader"
---

<p>uhd_image_loader – UHD Image Loader</p>
 <h2>DESCRIPTION</h2>
<p>Burn firmware and FPGA images onto connected Ettus Research devices.</p>
 <h2>SYNOPSIS</h2>
<pre><code>uhd_image_loader [OPTIONS]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt>List options:</dt> 
<dd>--help</dd> 
<dt>Device and loader arguments:</dt> 
<dd>--args=&quot;&quot;</dd> 
<dt>Custom firmware filepath:</dt> 
<dd>--fw-path=&quot;&quot;</dd> 
<dt>Custom FPGA filepath:</dt> 
<dd>--fpga-path=&quot;&quot;</dd> 
<dt>Don't burn firmware:</dt> 
<dd>--no-fw</dd> 
<dt>Don't burn FPGA:</dt> 
<dd>--no-fpga  </dd>
</dl> <h2>SPECIFYING A PARTICULAR DEVICE</h2>
<p>Without any arguments given through the <i>args=&quot;&quot;</i> option, this utility will start a session with the first Ettus Research device it sees. The arguments shown below will narrow down the utility's search for a particular device:</p>
 <h3>All devices</h3>
<p>The <i>name=</i> and <i>serial=</i> arguments can be used to specify any device except an uninitialized USB device or an OctoClock bootloader. The <i>type=</i> argument can be used to specify any device, as described below:</p>
<p>&quot;type=&quot; argument</p>
<p>Argument | Device</p>
<p>type=usrp2 | USRP N200, USRP N210</p>
<p>type=b200 | USRP B200, USRP B210</p>
<p>type=e3x0 | USRP E310</p>
<p>type=octoclock | OctoClock</p>

<p>NOTE: The USRP1, USRP2, and USRP B100 are not supported.</p>
 <h3>Network devices</h3>
<p>By default, this utility will check all network interfaces for network-based devices, but a specific IP address can be specified with the <i>addr=</i> argument.</p>
 <h3>NI-RIO devices</h3>
<p>An X-Series devices connected via PCIe can be specified by its NI-RIO resource through the <i>resource=</i> argument, and the RPC port through which to communicate with it can be specified with the <i>rpc-port=</i> argument. Using these options is not recommended, as their default values are almost always used.</p>
 <h3>OctoClock devices</h3>
<p>An OctoClock's name and serial are only exposed when the firmware is loaded, so if the device only has a bootloader, only the <i>addr=</i> argument can be used to find it.</p>
 <h2>DEVICE-SPECIFIC LOADER OPTIONS</h2>
<p>Certain devices have specific options for customizing their image loading process, and these can be passed in through the <i>--args=&quot;&quot;</i> option. These arguments are specified below:</p>
 <h3>USRP N200, USRP N210</h3>
<p>The <i>overwrite-safe</i> option will overwrite the device's safe-mode firmware and FPGA images. This is NOT RECOMMENDED, as these images serve as the backup if the device's primary images are corrupted.</p>

<p>The <i>reset</i> option will automatically reset the device once the loading process finishes. When the device resets, it will have its new images loaded.</p>
 <h3>USRP X300, USRP X310 (Ethernet only)</h3>
<p>The <i>configure</i> option will automatically reset the device once the loading process finishes. When the device resets, it will have its new FPGA image loaded.</p>

<p>The <i>verify</i> option will tell the device to internally verify the integrity of the image as it loads. This greatly increases the loading time.</p>
 <h2>EXAMPLES</h2> <h3>Load only the default FPGA image onto a specific N2x0 device and reset</h3>
<p>uhd_image_loader --args=&quot;type=usrp2,addr=192.168.10.2,reset&quot; --no-fw</p>
 <h3>Load a custom FPGA image onto a specific X3x0 device</h3>
<p>uhd_image_loader --args=&quot;type=x300,addr=192.168.40.2&quot; --fpga-path=&quot;/home/user/my_x300_fpga_image.bit&quot;</p>

 <h2>SEE ALSO</h2>
<p>UHD documentation: <b>http://files.ettus.com/manual/</b></p>
<p>GR-UHD documentation: <b>http://gnuradio.org/doc/doxygen/page_uhd.html</b></p>
<p>Other UHD programs:</p>
<p><a href="/docs/linux/man/1-uhd_images_downloader/">uhd_images_downloader</a>(1) <a href="/docs/linux/man/1-usrp2_card_burner/">usrp2_card_burner</a>(1)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Nicholas Corgan for the Debian project (but may be used by others).</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2015-2022 Ettus Research, A National Instruments Brand</p>
<p>This program is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
