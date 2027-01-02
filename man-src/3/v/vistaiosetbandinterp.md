---
title: "VistaIOSetBandInterp(3)"
name: "vistaiosetbandinterp"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vistaiosetbandinterp/"
description: "VistaIOSetBandInterp – set image band interpretation attributes"
---

<p>VistaIOSetBandInterp – set image band interpretation attributes</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;vistaio.h&gt;
VistaIOBoolean VistaIOSetBandInterp (VistaIOImage image, VistaIOBandInterp frame_interp, int nframes, VistaIOBandInterp viewpoint_interp, int nviewpoints, VistaIOBandInterp color_interp, int ncolors, VistaIOBandInterp component_interp, int ncomponents);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>image</i></dt> 
<dd>Specifies the image whose attributes are to be set.</dd> 
<dt><i>frame_interp</i>, <i>nframes</i></dt> 
 
<dt><i>viewpoint_interp</i>, <i>nviewpoints</i></dt> 
 
<dt><i>color_interp</i>, <i>ncolors</i></dt> 
 
<dt><i>component_interp</i>, <i>ncomponents</i></dt> 
<dd>Specify values for various band interpretation attributes.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>VistaIOSetBandInterp</b> provides a convenient way to simultaneously set all of the standard attributes describing how an image's bands are to be interpreted.</p>
<p>The <i>frame_interp</i>, <i>viewpoint_interp</i>, <i>color_interp</i> and <i>component_interp</i> arguments supply values for the correspondingly-named attributes. If any of these values is the constant <b>VistaIOBandInterpNone</b>, the corresponding attribute is omitted from the image.</p>
<p>Similarly, the <i>nframes</i>, <i>nviewpoints</i>, <i>ncolors</i>, and <i>ncomponents</i> arguments supply values for other correspondingly-named attributes. The product of these values should equal the total number of bands in the image.</p> <h2>RETURN VALUES</h2>
<p><b>VistaIOSetBandInterp</b> returns <small><b>TRUE</b></small> if successful, and <small><b>FALSE</b></small> on encountering an error.</p> <h2>SEE ALSO</h2>
<p><b>VistaIOBandInterp</b>(3), <b>VistaIOImage</b>(3),</p>
 <h2>DIAGNOSTICS</h2>
<dl> 
<dt>``No. bands conflicts with no. of frames, etc.''</dt> 
<dd>The product of the numbers of frames, viewpoints, colors, and components specified is isn't equal to the number of bands in the image.</dd>
</dl> <h2>AUTHOR</h2>
<p>Art Pope &lt;pope@cs.ubc.ca&gt;</p>
<p>Adaption to vistaio: Gert Wollny &lt;gw.fossdev@gmail.com&gt;</p>
