---
title: "dtmerge(1)"
name: "dtmerge"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dtmerge/"
description: "dtmerge – merge an overlay or parameters into a base device-tree"
---

<p>dtmerge – merge an overlay or parameters into a base device-tree</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>dtmerge</code></td> <td>[<b>-d</b>] <i>base-dtb</i> <i>merged-dtb</i> <i>overlay-dtb</i> [<i>param=val</i>...]</td> </tr>
</table><table> <tr> <td><code>dtmerge</code></td> <td><b>-h</b></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><b>dtmerge</b> is a command line utility for merging overlays and/or device-tree parameters with a base device-tree. See <b>[DTREE]</b> for more information.</p>
<p>The base device-tree (in dtb format) is always specified as the first (non-option) argument. The second argument is the output filename, which will also be in dtb format. The third argument provides the name of the overlay to merge into the base tree. If this is &quot;-&quot; then no overlay is used and the utility will simply customize the base tree with any parameters given.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b></dt> 
<dd>Show debug output during operation.</dd> 
<dt><b>-h</b></dt> 
<dd>Displays help on the application.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt><b>dtmerge /boot/bcm2711-rpi-4-b.dtb out.dtb - spi=on i2c=on</b></dt> 
<dd>Produce a device-tree for the Raspberry Pi 4 in &quot;out.dtb&quot; which has the SPI and I2C interfaces activated.</dd> 
<dt><b>dtmerge /boot/bcm2710-rpi-3-b-plus.dtb out.dtb /boot/overlays/gpio-shutdown.dtbo</b></dt> 
<dd>Produce a device-tree for the Raspberry Pi 3+ in &quot;out.dtb&quot; which includes the GPIO shutdown overlay (with all parameters set to their default).</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>dtoverlay</b>(1), <b>dtparam</b>(1), <b>[DTREE]</b></p> <h2>REFERENCES</h2>
<dl> 
<dt><b>[DTREE]</b></dt> 
<dd>https://www.raspberrypi.com/documentation/computers/configuration.html#part5.2</dd>
</dl>
