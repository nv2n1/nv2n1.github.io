---

title: "ppm3d(1)"
name: "ppm3d"
section: "1"
letter: "p"
url: "/docs/linux/man/1-ppm3d/"
description: "ppm3d – convert two portable pixmap into a red/blue 3d glasses pixmap"
---

<p> ppm3d &#8211; convert two portable pixmap into a red/blue 3d glasses pixmap </p>
<h2>SYNOPSIS</h2>
<p> <code>ppm3d</code> <i>leftppmfile</i> <i>rightppmfile</i> [<i>horizontal_offset</i>]  </p>
<h2>DESCRIPTION</h2>
<p> Reads two portable pixmaps as input. Produces a portable pixmap as output, with the images overlapping by <i>horizontal_offset </i> </p>
<p> pixels in blue/red format. </p>
<p> <i>horizontal_offset</i> defaults to 30 pixels. Pixmaps MUST be the same size. </p>
<h2>SEE ALSO</h2>
<p> <a href="/docs/linux/man/5-ppm/">ppm</a>(5)  </p>
<h2>AUTHOR</h2>
<p> Copyright (C) 1993 by David K. Drum. </p>
