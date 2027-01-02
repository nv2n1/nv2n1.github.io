---
title: "hydrasdr_gpiodir(1)"
name: "hydrasdr_gpiodir"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hydrasdr_gpiodir/"
description: "hydrasdr_gpiodir – tool to read and reconfigure device GPIO pin direction settings"
---

<p>hydrasdr_gpiodir – tool to read and reconfigure device GPIO pin direction settings</p> <h2>DESCRIPTION</h2>
<p><b>WARNING</b> this tool reconfigure GPIO Direction IN/OUT and can destroy GPIO/MCU in case of mistake</p> <h2>USAGE:</h2>
<p><b>-p</b>, <b>--port_no</b> &lt;p&gt;: set port number&lt;p&gt;[0,7] for subsequent read/write operations</p>
<p><b>-n</b>, <b>--pin_no</b> &lt;n&gt;: set pin number&lt;n&gt;[0,31] for subsequent read/write operations</p>
<p><b>-r</b>, <b>--read</b>: read port number/pin number direction specified by last <b>-n</b> argument, or all port/pin</p>
<p><b>-w</b>, <b>--write</b> &lt;v&gt;: write value port direction specified by last <b>-n</b> argument with value&lt;v&gt;[0,1](0=IN,1=OUT)</p>
<p>-s [serial_number_64bits]: Open board with specified 64bits serial number.</p> <h2>EXAMPLES</h2>
<p>hydrasdr_gpiodir -p 0 -n 12 -r # reads gpio direction from port 0 pin number 12</p>
<p>hydrasdr_gpiodir -r # reads gpio direction on all pins and all ports</p>
<p>hydrasdr_gpiodir -p 0 -n 10 -w 1 # writes gpio direction port 0 pin number 10 with 1(output) decimal</p> <h2>AUTHORS</h2><p> <b>HydraSDR RFOne</b> <br/> was primarily written by Benjamin VERNOUX.</p> <h2>SEE ALSO</h2>
<p>Package documentation in /usr/share/doc/hydrasdr-tools/</p>
<p>For more information visit https://www.hydrasdr.com</p>
