---
title: "am7xxx-modeswitch(1)"
name: "am7xxx-modeswitch"
section: "1"
letter: "a"
url: "/docs/linux/man/1-am7xxx-modeswitch/"
description: "am7xxx-modeswitch – change the operational mode of am7xxx based devices"
---

<p>am7xxx-modeswitch – change the operational mode of am7xxx based devices</p> <h2>SYNOPSIS</h2>
<pre><code>am7xxx-modeswitch</code></pre><h2>DESCRIPTION</h2>
<p>am7xxx-modeswitch(1) is a minimal replacement of usb-modeswitch to use with am7xxx devices (e.g. Acer C110 or Philips PPX projectors) to switch from the mass storage device mode to the generic display mode.</p>
<p>It is handy on systems where usb-modeswitch is not available, like Windows.</p> <h2>EXAMPLE OF USE</h2> <pre>am7xxx-modeswitch</pre> <h2>EXIT STATUS</h2>
<p><b>0</b></p>
<p>Success</p>
<p><b>!0</b></p>
<p>Failure (libusb error)</p> <h2>AUTHORS</h2>
<p>Antonio Ospite</p> <h2>RESOURCES</h2>
<p>Main web site: http://git.ao2.it/libam7xxx.git</p> <h2>COPYING</h2>
<p>Copyright (C) 2012-2014 Antonio Ospite &lt;ao2@ao2.it&gt;</p>
<p>This program is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p>
