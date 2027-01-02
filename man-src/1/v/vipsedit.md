---
title: "vipsedit(1)"
name: "vipsedit"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vipsedit/"
description: "vipsedit – edit header of a vips image file"
---

<p>vipsedit – edit header of a vips image file</p> <h2>SYNOPSIS</h2>
<pre><code>vipsedit [OPTION...] vipsfile</code></pre><h2>DESCRIPTION</h2>
<p><b>vipsedit</b> alters a VIPS image file's header. This is useful for setting the resolution, for example.</p>
<p>The options are:</p>
<p> <br/> -x, --xsize=N set Xsize to N <br/> -y, --ysize=N set Ysize to N <br/> -b, --bands=N set Bands to N <br/> -f, --format=F set BandFmt to F (eg. uchar) <br/> -i, --interpretation=I <br/> set Interpretation to I (eg. xyz) <br/> -c, --coding=C set Coding to C (eg. labq) <br/> -X, --xres=R set Xres to R pixels/mm <br/> -Y, --yres=R set Yres to R pixels/mm <br/> -u, --xoffset=N set Xoffset to N <br/> -v, --yoffset=N set Yoffset to N <br/> -e, --setext replace extension block with stdin</p>
<p>Be very careful when changing Xsize, Ysize, BandFmt or Bands. vipsedit does no checking!</p>
 <h2>EXAMPLES</h2>
<p>To set the Xsize to 512 and Bands to 6:</p>
<p> <br/> vipsedit --xsize=512 --bands=6 fred.v</p>
<p>or</p>
<p> <br/> vipsedit -x 512 -b 6 fred.v</p>
<p>Extract the XML metadata from an image with <b>vipsheader(1),</b> edit it, and reattach with <b>vipsedit(1).</b></p>
<p> <br/> vipsheader -f getext fred.v | sed s/banana/pineapple/ | vipsedit -e fred.v</p>
 <h2>RETURN VALUE</h2>
<p>returns 0 on success and non-zero on error.</p> <h2>SEE ALSO</h2>
<p>vipsheader(1)</p> <h2>COPYRIGHT</h2>
<p>K. Martinez 1993</p>
