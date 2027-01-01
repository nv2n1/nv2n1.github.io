---
title: "dcfujiturn16(1)"
name: "dcfujiturn16"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dcfujiturn16/"
description: "dcfujiturn/dcfujiturn16 – Alternative rotation for dcraw processed images"
---

<p>dcfujiturn/dcfujiturn16 – Alternative rotation for dcraw processed images</p> <h2>SYNOPSIS</h2>
<pre><code>dcraw -c -j dscf0000.raf | dcfujiturn &gt; dscf0000.ppm
dcraw -c -j -4 dscf0000.raf | dcfujiturn16 &gt; dscf0000.ppm</code></pre><h2>DESCRIPTION</h2>
<p>UNIX filter to correct the 45-degree rotation in images from Fuji digital cameras. <br/> Some Fuji digital cameras have a unique CCD sensor placed at a 45 degree angle. The raw output for this sensor is rotated relative to other camera brands. <b>dcfujiturn</b> and <b>dcfujiturn16</b> provide an alternative to the automatic rotation present in dcraw producing a larger resolution image.</p>
<p><b>dcfujiturn16</b> works on 16 bit linear ppm data if you are using <b>dcraw -4</b> to generate your output</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-dcraw/">dcraw</a>(1), dcfuji_green(1)</p> <h2>AUTHOR</h2>
<p>Written by Steve King for debian.</p>
