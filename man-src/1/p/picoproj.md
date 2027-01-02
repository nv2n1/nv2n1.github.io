---
title: "picoproj(1)"
name: "picoproj"
section: "1"
letter: "p"
url: "/docs/linux/man/1-picoproj/"
description: "picoproj – test program for libam7xxx"
---

<p>picoproj – test program for libam7xxx</p> <h2>SYNOPSIS</h2>
<pre><code>picoproj [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>picoproj(1) is a minimal example to show how to use libam7xxx to display a static image; it will not perform any image rescaling or conversion, images larger than the device native resolution can be wrongly displayed.</p> <h2>OPTIONS</h2>
<p><b>-d</b> <i>&lt;index&gt;</i></p>
<p>the device index (default is 0)</p>
<p><b>-f</b> <i>&lt;filename&gt;</i></p>
<p>the image file to upload</p>
<p><b>-F</b> <i>&lt;format&gt;</i></p>
<p>the image format to use (default is JPEG)</p><p><b>SUPPORTED FORMATS:</b></p>

<p>•1 - JPEG</p>

<p>•2 - NV12</p> <p><b>-l</b> <i>&lt;log level&gt;</i></p>
<p>the verbosity level of libam7xxx output (0-5)</p>
<p><b>-p</b> <i>&lt;power mode&gt;</i></p>
<p>the power mode of device, between 0 (off) and 4 (turbo)</p><p>WARNING: Level 2 and greater require the master AND the slave connector to be plugged in.</p> <p><b>-z</b> <i>&lt;zoom mode&gt;</i></p>
<p>the display zoom mode, between 0 (original) and 4 (tele)</p>
<p><b>-W</b> <i>&lt;image width&gt;</i></p>
<p>the width of the image to upload</p>
<p><b>-H</b> <i>&lt;image height&gt;</i></p>
<p>the height of the image to upload</p>
<p><b>-h</b></p>
<p>show the help message</p> <h2>EXAMPLE OF USE</h2> <pre>picoproj -f file.jpg -F 1 -l 5 -W 800 -H 480</pre> <h2>EXIT STATUS</h2>
<p><b>0</b></p>
<p>Success</p>
<p><b>!0</b></p>
<p>Failure (libam7xxx error)</p> <h2>AUTHORS</h2>
<p>Antonio Ospite and Reto Schneider</p> <h2>RESOURCES</h2>
<p>Main web site: http://git.ao2.it/libam7xxx.git</p> <h2>COPYING</h2>
<p>Copyright (C) 2012-2014 Antonio Ospite &lt;ao2@ao2.it&gt;</p>
<p>This program is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p>
