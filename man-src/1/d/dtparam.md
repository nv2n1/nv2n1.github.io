---
title: "dtparam(1)"
name: "dtparam"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dtparam/"
description: "dtparam – mainpulate parameters of the base device-tree"
---

<p>dtparam – mainpulate parameters of the base device-tree</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>dtparam</code></td> <td>[<i>param=val</i>...]</td> </tr>
</table><table> <tr> <td><code>dtparam</code></td> <td><b>-h</b> [<i>param</i>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><b>dtparam</b> is a command line utility for manipulating the base device-tree's parameters. For example, it can be used to enable the SPI or I2C interfaces at runtime without rebooting. If <b>dtparam</b> is run without any argument, it prints the names of all base device-tree parameters and their description.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b> [<i>param</i>]</dt> 
<dd>If given without <i>param</i> displays help on the application overall. If <i>param</i> is specified, prints help about that parameter in the base device-tree.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt><b>sudo dtparam spi=on</b></dt> 
<dd>Enable the SPI interface on the GPIO header. Note that root privileges are usually required for manipulating the base device-tree (hence, sudo in the example).</dd> 
<dt><b>dtparam -h spi</b></dt> 
<dd>Print help about the &quot;spi&quot; parameter.</dd> 
<dt><b>sudo dtparam audio=off</b></dt> 
<dd>Disable the audio output.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>dtoverlay</b>(1), <b>dtmerge</b>(1), <b>[DTREE]</b></p> <h2>REFERENCES</h2>
<dl> 
<dt><b>[DTREE]</b></dt> 
<dd>https://www.raspberrypi.com/documentation/computers/configuration.html#part3.5.2</dd>
</dl>
