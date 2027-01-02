---
title: "hydrasdr_spiflash(1)"
name: "hydrasdr_spiflash"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hydrasdr_spiflash/"
description: "hydrasdr_spiflash – Get and Set hardware memory."
---

<p>hydrasdr_spiflash – Get and Set hardware memory.</p> <h2>DESCRIPTION</h2>
<p>Get and Set hardware memory, reading data from device into a file, or writing data from a file into the device.</p> <h2>OPTIONS</h2>
<p><b>-a</b>, <b>--address</b> &lt;n&gt;: starting address (default: 0)</p>
<p><b>-l</b>, <b>--length</b> &lt;n&gt;: number of bytes to read (default: 0)</p>
<p><b>-r</b> &lt;filename&gt;: Read data into file (SPIFI@0x80000000).</p>
<p><b>-w</b> &lt;filename&gt;: Write data from file.</p>
<p>[-s serial_number_64bits]: Open board with specified 64bits serial number.</p> <h2>AUTHORS</h2><p> <b>HydraSDR RFOne</b> <br/> was primarily written by Benjamin VERNOUX.</p> <h2>SEE ALSO</h2>
<p>Package documentation in /usr/share/doc/hydrasdr-tools/</p>
<p>For more information visit https://www.hydrasdr.com</p>
