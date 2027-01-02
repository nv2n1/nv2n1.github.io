---
title: "hydrasdr_gpio(1)"
name: "hydrasdr_gpio"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hydrasdr_gpio/"
description: "hydrasdr_gpio – read or write data to GPIO ports and pins"
---

<p>hydrasdr_gpio – read or write data to GPIO ports and pins</p> <h2>DESCRIPTION</h2> <h3>Usage:</h3>
<p>-p, --port_no &lt;p&gt;: set port number&lt;p&gt;[0,7] for subsequent read/write operations</p>
<p>-n, --pin_no &lt;n&gt;: set pin number&lt;n&gt;[0,31] for subsequent read/write operations</p>
<p>-r, --read: read port number/pin number value and direction specified by last -n argument, or all port/pin</p>
<p>-w, --write &lt;v&gt;: write value specified by last -n argument with value&lt;v&gt;[0,1]</p>
<p>-s [serial_number_64bits]: Open board with specified 64bits serial number.</p> <h2>EXAMPLES</h2>
<p>hydrasdr_gpio -p 0 -n 12 -r # reads from port 0 pin number 12</p>
<p>hydrasdr_gpio -r # reads all pins on all ports</p>
<p>hydrasdr_gpio -p 0 -n 10 -w 1 # writes port 0 pin number 10 with 1 decimal</p>
<p>Hardware Info HydraSDR:</p>
<p>LED1(out): -p 0 -n 12 (0=OFF, 1=ON)</p>
<p>Enable R828D(out): -p 1 -n 7 (0=OFF, 1=ON)</p>
<p>Enable BiasT(out): -p 1 -n 13 (0=OFF, 1=ON)</p> <h2>AUTHORS</h2><p> <b>HydraSDR RFOne</b> <br/> was primarily written by Benjamin VERNOUX.</p> <h2>SEE ALSO</h2>
<p>Package documentation in /usr/share/doc/hydrasdr-tools/</p>
<p>For more information visit https://www.hydrasdr.com</p>
