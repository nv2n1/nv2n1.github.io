---
title: "gpsinit(8)"
name: "gpsinit"
section: "8"
letter: "g"
url: "/docs/linux/man/8-gpsinit/"
description: "gpsinit – initialize CAN kernel modules for GPSD"
---

<p>gpsinit – initialize CAN kernel modules for GPSD</p> <h2>SYNOPSIS</h2>
<p>gpsinit [-n control] [-s speed] module_name [interface_name]</p><p>gpsinit -h</p><p>gpsinit -V</p><h2>DESCRIPTION</h2>
<p><b>gpsinit</b> initializes whatever kernel-level modules are needed to enable special non-serial hardware to communicate with a gpsd instance. Note: it will need root permissions to load modules and perform other special operations, such as changing kernel-interface baudrates.</p>
<p>At present, all modes of this tool are concerned with setting up kernel-level interfaces to hardware on a CAN (Control Area Network) speaking NMEA2000.</p>
<p>The program accepts the following options:</p>
<p><b>-h</b></p>
<p>Display a brief help text.</p>
<p><b>-n</b></p>
<p>Set the CAN network number. The default is 0.</p>
<p><b>-s</b></p>
<p>Set the baudrate to be used to communicate over the serial line to the CAN hardware. The default is 38400 baud.</p>
<p><b>-V</b></p>
<p>Display the version of gpsinit.</p>
<p>The parameter <b>module_name</b> is mandatory. The socket CAN driver module <b>module_name.ko</b> will be loaded. <b>gpsinit</b> recognize the following module names:</p>
<p><b>plx_pci</b>, <b>esd_usb2</b>, <b>vcan</b>, <b>slcan</b></p>
<p>The parameter <b>interface_name</b> and <b>-s</b> <b>speed</b> can used here.</p>
<p><b>beaglebone</b></p>
<p>The dcan module needed for the beaglebone is part of the Linux kernel, so no module is loaded in this case.</p>
<p>The parameter <b>interface_name</b> is needed for slcan hardware only. It gives the name of the serial device to which the SL CAN hardware is connected. The default is /dev/ttyUSB0.</p> <h2>EXAMPLES</h2>
<p>All the following examples probably need to be run as root.</p>
<p><b>gpsinit plx_pci</b></p>
<p>Attempt to load the module plx_pci and initialize net 0 for the connection to a NMEA2000 network. It will set the baudrate to 250kBits.</p>
<p><b>gpsinit -n 1 plx_pci</b></p>
<p>As above, but use net 1.</p>
<p><b>gpsinit -s 38400 slcan /dev/ttyUSB0</b></p>
<p>Attempt to load the module slcan and talk to the hardware at 38400 baud connected to port /dev/ttyUSB0.</p>
<p><b>gpsinit -h</b></p>
<p>Display a brief help message.</p>
<p><b>gpsinit -v</b></p>
<p>Display the version of gpsinit.</p> <h2>RETURN VALUES</h2>
<p><b>0</b></p>
<p>on success.</p>
<p><b>1</b></p>
<p>on failure</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-gpsd/">gpsd</a></b>(8), <b><a href="/docs/linux/man/1-gps/">gps</a></b>(1)</p> <h2>RESOURCES</h2>
<p><b>Project web site:</b> <i></i> &lt;https://gpsd.io/&gt;</p> <h2>COPYING</h2>
<p>This file is Copyright 2013 by the GPSD project <br/> SPDX-License-Identifier: BSD-2-clause</p> <h2>AUTHOR</h2>
<p>Reinhard Arlt</p>
