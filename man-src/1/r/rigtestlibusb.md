---
title: "rigtestlibusb(1)"
name: "rigtestlibusb"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rigtestlibusb/"
description: "rigtestlibusb – print summary of USB devices attached to the system."
---

<p>rigtestlibusb – print summary of USB devices attached to the system.</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>rigtestlibusb</code></td> <td>[<b>-v</b>] [<b>-d</b> <i>device</i>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>Command line utility to print a summary USB devices attached to the system. More detail is obtained by use of the <b>-v</b> option.</p> <h2>OPTIONS</h2>
<p>This program accepts the following options.</p>
<dl> 
<dt><b>-v</b></dt> 
<dd>Print more detail about the USB devices.</dd>
<dd><b>Note</b>: Unlike other <b>Hamlib</b> utilities, this option is not cumulative.</dd></dl>
<dl> 
<dt><b>-d</b>, <b><i>/dev/bus/usb/...</i></b></dt> 
<dd>Print information on a specific USB device.</dd>
<dd><b>Note</b>: On a current Debian 12 system this fails with:</dd> 
 
<dd> <pre>$ rigtestlibusb -v -d /dev/bus/usb/002/009 
Testing wrapped devices is not supported on your platform
    </pre> </dd></dl> <h2>BUGS</h2>
<p>This woefully incomplete document.</p>
<p>Limited understanding of the intended use cases of this utility. Perhaps more useful on systems that lack an <b>lsusb</b>(1) utiltiy.</p> <h2>COPYING</h2>
<p>This file is part of Hamlib, a project to develop a library that simplifies radio, rotator, and amplifier control functions for developers of software primarily of interest to radio amateurs and those interested in radio communications.</p>
<p>Copyright © 2000-2011 Stephane Fillod <br/> Copyright © 2000-2026 the Hamlib Group (various contributors) <br/> Copyright © 2010-2026 Nate Bargmann</p>
<p>This is free software; see the file COPYING for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-rigctl/">rigctl</a></b>(1), <b>hamlib</b>(7)</p> <h2>COLOPHON</h2>
<p>Links to the Hamlib Wiki, Git repository, release archives, and daily snapshot archives are available via <a href="http://www.hamlib.org">hamlib.org</a>.</p>
