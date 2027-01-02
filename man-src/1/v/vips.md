---
title: "vips(1)"
name: "vips"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vips/"
description: "vips – run vips operations from the command line"
---

<p>vips – run vips operations from the command line</p> <h2>SYNOPSIS</h2>
<pre><code>vips [options] [command] [command-options] [command-args]</code></pre><h2>DESCRIPTION</h2>
<p><b>vips(1)</b> is the VIPS universal main program. You can use it to run any VIPS operation from the command line, to query the VIPS class hierarchy, and to maintain parts of the VIPS library.</p>
<p>To run a VIPS operation, the first argument should be the name of the operation and following arguments should be the operation arguments. For example:</p>
<p> <br/> $ vips invert lena.v lena2.v</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-l BASE-NAME, --list=BASE-NAME</b></dt> 
<dd>List operations below BASE-NAME. This prints a one-line summary of every operation in vips below the class BASE-NAME, where BASE-NAME may be a full vips class name, or a nickname. <p>If BASE-NAME is not supplied, this will list all classes below VipsOperation.</p>  </dd> 
<dt><b>-p PLUGIN, --plugin=PLUGIN</b></dt> 
<dd>Load PLUGIN. Note that plugins in $VIPSHOME/lib/vips-plugins-MAJOR.MINOR are loaded automatically.  </dd> 
<dt><b>-v, --version</b></dt> 
<dd>Show VIPS version.  </dd> 
<dt><b>-c NAME, --completion NAME</b></dt> 
<dd>Print completions for <b>NAME</b>  </dd>
</dl> <h2>COMMANDS</h2>
<dl> 
<dt><b>operation-name operation-arguments</b></dt> 
<dd>Execute a named operation, for example add.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>Run a vips operation. Operation options must follow the operation name.</p>
<p> <br/> $ vips insert lena.v lena2.v out.v 0 0 --background &quot;128 0 0&quot;</p>
<p>Get a &quot;usage&quot; message for an operation.</p>
<p> <br/> $ vips insert <br/> insert image @sub into @main at @x, @y <br/> usage: <br/> insert main sub out x y <br/> where: <br/> main - Main input image, input VipsImage <br/> sub - Sub-image to insert into main image, input VipsImage <br/> out - Output image, output VipsImage <br/> x - Left edge of sub in main, input gint 			 default: 0 			 min: -100000000, max: 100000000 <br/> y - Top edge of sub in main, input gint 			 default: 0 			 min: -100000000, max: 100000000 <br/> optional arguments: <br/> expand - Expand output to hold all of both inputs, input gboolean 			 default: false <br/> background - Colour for new pixels, input VipsArrayDouble <br/> operation flags: sequential</p>
<p>List all draw operations.</p>
<p> <br/> $ vips -l draw <br/> VipsDraw (draw), draw operations <br/> VipsDrawink (drawink), draw with ink operations <br/> VipsDrawRect (draw_rect), paint a rectangle on an image <br/> VipsDrawMask (draw_mask), draw a mask on an image <br/> VipsDrawLine (draw_line), draw a line on an image <br/> VipsDrawCircle (draw_circle), draw a circle on an image <br/> VipsDrawFlood (draw_flood), flood-fill an area <br/> VipsDrawImage (draw_image), paint an image into another image <br/> VipsDrawSmudge (draw_smudge), blur a rectangle on an image</p>
 <h2>RETURN VALUE</h2>
<p>returns 0 on success and non-zero on error.</p> <h2>SEE ALSO</h2>
<p>vipsheader(1)</p> <h2>COPYRIGHT</h2>
<p>The National Gallery and Birkbeck College, 1989-1996.</p>
