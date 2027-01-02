---
title: "VistaIOBandInterp(3)"
name: "vistaiobandinterp"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vistaiobandinterp/"
description: "VistaIOImageFrameInterp, VistaIOImageViewpointInterp, VistaIOImageColorInterp, VistaIOImageComponentInterp – image band interpretation"
---

<p>VistaIOImageFrameInterp, VistaIOImageViewpointInterp, VistaIOImageColorInterp, VistaIOImageComponentInterp – image band interpretation</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;vistaio.h&gt;
VistaIOBandInterp VistaIOImageFrameInterp (VistaIOImage image)
VistaIOBandInterp VistaIOImageViewpointInterp (VistaIOImage image)
VistaIOBandInterp VistaIOImageColorInterp (VistaIOImage image)
VistaIOBandInterp VistaIOImageComponentInterp (VistaIOImage image)
typedef enum {
	VistaIOBandInterpNone,	/* no interpretation */
	VistaIOBandInterpOther,	/* unknown interpretation */
	VistaIOBandInterpStereoPair,	/* describing camera viewpoints */
	VistaIOBandInterpRGB,	/* describing color channels */
	VistaIOBandInterpComplex,	/* describing vector components */
	VistaIOBandInterpGradient,
	VistaIOBandInterpIntensity,
	VistaIOBandInterpOrientation
} VistaIOBandInterp;</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>image</i></dt> 
<dd>Specifies an image for which band interpretation information is sought.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>These four routines return information about how an image's bands are to be interpreted. Each reports on one of four band interpretation dimensions: motion sequence frame, camera viewpoint, color channel, or vector component.</p> <h2>RETURN VALUES</h2>
<p>Each routine examines the size of its respective dimension (e.g., <b>nframes</b>), plus any band interpretation attribute for its dimension (e.g., <b>frame_interp</b>) and returns a value based on them. Specifically:</p>
<ul> <li>if the size of the dimension is 1 and there is no band interpretation attribute, it returns <b>VistaIOBandInterpNone</b></li> <li><b>VistaIOImageViewpointInterp</b> returns <b>VistaIOBandInterpStereoPair</b> if <i>image</i> is a standard stereo pair (i.e., <b>nviewpoints: 2</b> and <b>viewpoint_interp: stereo_pair</b>)</li> <li><b>VistaIOImageColorInterp</b> returns <b>VistaIOBandInterpRGB</b> if <i>image</i> is a standard RGB color image (i.e., <b>ncolors: 3</b> and <b>color_interp:</b> <b>rgb</b>)</li> <li><b>VistaIOImageComponentInterp</b> returns <b>VistaIOBandInterpComplex</b> if <i>image</i> is a standard complex image (i.e., <b>ncomponents: 2</b> and <b>component_interp: complex</b>)</li> <li><b>VistaIOImageComponentInterp</b> returns <b>VistaIOBandInterpGradient</b> if <i>image</i> is a standard gradient image (i.e., <b>ncomponents: 1</b> or <b>2</b>, and <b>component_interp: gradient</b>)</li> <li><b>VistaIOImageComponentInterp</b> returns <b>VistaIOBandInterpIntensity</b> if <i>image</i> is a standard intensity image (i.e., <b>ncomponents: 1</b> and <b>component_interp: intensity</b>)</li> <li><b>VistaIOImageComponentInterp</b> returns <b>VistaIOBandInterpOrientation</b> if <i>image</i> is a standard orientation image (i.e., <b>ncomponents: 1</b> and <b>component_interp: orientation</b>)</li> <li>each routine returns <b>VistaIOBandInterpOther</b> otherwise</li>
</ul> <h2>SEE ALSO</h2>
<p><b>VistaIOSetBandInterp</b>(3), <b>VistaIOImage</b>(3),</p>
 <h2>DIAGNOSTICS</h2>
<p>A warning is issued and VistaIOBandInterpOther is returned if a dimension's size (e.g., <b>ncolors</b>) and the corresponding band interpretation attribute (e.g., <b>color_interp</b>) are inconsistent.</p>
<p>A warning is also issued if the product of the four dimension's sizes does not equal the total number of bands in the image.</p> <h2>AUTHOR</h2>
<p>Art Pope &lt;pope@cs.ubc.ca&gt;</p>
<p>Adaption to vistaio: Gert Wollny &lt;gw.fossdev@gmail.com&gt;</p>
