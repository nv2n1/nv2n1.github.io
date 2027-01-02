---
title: "myrescue-bitmap2ppm(2)"
name: "myrescue-bitmap2ppm"
section: "2"
letter: "m"
url: "/docs/linux/man/2-myrescue-bitmap2ppm/"
description: "myrescue-bitmap2ppm – Visualisation of the block bitmap for myrescue"
---

<p>myrescue-bitmap2ppm – Visualisation of the block bitmap for myrescue</p> <h2>SYNOPSIS</h2>
<pre><code>myrescue-bitmap2ppm bitmap-file width [ rows width ] ...</code></pre><h2>DESCRIPTION</h2>
<p>myrescue-stat reads a block bitmap from myrescue(1) and generates a visualisation of each blocks condition.</p>
<p>The image is written to stdout in <a href="/docs/linux/man/5-ppm/">PPM</a>(5) format. You can pipe the output into one of the netpbm converters or into <a href="/docs/linux/man/1-imagemagick/">ImageMagick</a>(1) to convert it to a more common format like PNG.</p>
<p>Successfully copied blocks are shown as green pixels. Yellow-green-ish pixels indicate blocks that could be copied, but it took unusually long, indicating that this area might be near-failing. Yellow blocks have been tried once, but could not be read, red blocks could not be read on multiple attempts. Black pixels indicate blocks that have not yet been handled.</p>
<p>The pixels are arranged left-to right, with the first block in the upper left pixel. The width of the image must be specified on the command line - just pick any value.</p>
<p>In case of partially defective discs you might start by having myrescue do a random jump-around scan (option <b>-J</b>) and continually check the visualized block bitmap. If you are lucky, you might begin to see some structure in the image. If these structures somehow run diagonally, you can adjust the width until you get vertical stripes of defective areas. What this means depends on the internal layout of the disc, but it could be defective heads, platters, sectors, cracks, a factory workers hair, ...</p>
<p>Usually internally discs have different zones, so after a few (hundred?) rows you might see the vertical structures bend off. To adjust the image, you can tell the tool to switch to a different width after a certain number of rows. Repeat this until you identified all zones. The last width will be used up to the end of the bitmap.</p>
<p>The resulting image will have the maximum width necessary to accommodate all zones. Zones with shorter widths will be padded on the right with blue pixels.</p>
<p>You can now use this information to manually fine-tune the myrescue calls to concentrate on areas with higher probability of rescue.</p> <h2>AUTHORS</h2>
<p>Kristof Koehler &lt;kristofk@users.sourceforge.net&gt;</p> <h2>SEE ALSO</h2>
<p><b>myrescue(1), <a href="/docs/linux/man/5-ppm/">ppm</a>(5), <a href="/docs/linux/man/1-imagemagick/">ImageMagick</a>(1)</b></p>
<p>http://myrescue.sourceforge.net/</p>
