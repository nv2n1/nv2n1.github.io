---
title: "VistaIOSelectDestImage(3)"
name: "vistaioselectdestimage"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vistaioselectdestimage/"
description: "VistaIOSelectDestImage – select a destination for an image operation"
---

<p>VistaIOSelectDestImage – select a destination for an image operation</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;vistaio.h&gt;
VistaIOImage VistaIOSelectDestImage (routine, dest, nbands, nrows, ncolumns, pixel_repn)
VistaIOStringConst routine;
VistaIOImage dest;
int nbands, nrows, ncolumns;
VistaIORepnKind pixel_repn;
</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>routine</i></dt> 
<dd>Names the routine that is using <b>VistaIOSelectDestImage</b> to check its arguments. This name is included in any error messages produced by <b>VistaIOSelectDestImage</b>.</dd> 
<dt><i>dest</i></dt> 
<dd>Is the destination image specified for the operation. If <i>dest</i> is <small><b>NULL</b></small> a suitable destination image will be created. Otherwise the image <i>dest</i> will be checked to ensure it has the appropriate properties.</dd> 
<dt><i>nbands</i></dt> 
<dd>Specifies the number of bands the destination image should have.</dd> 
<dt><i>nrows</i></dt> 
<dd>Specifies the number of rows the destination image should have.</dd> 
<dt><i>ncolumns</i></dt> 
<dd>Specifies the number of columns the destination image should have.</dd> 
<dt><i>pixel_repn</i></dt> 
<dd>Specifies the pixel representation that the destination image should have.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>VistaIOSelectDestImage</b> establishes a destination for an image operation. If a destination image is supplied to <b>VistaIOSelectDestImage</b>, it checks that the image has the properties specified by <i>nbands</i>, <i>nrows</i>, <i>ncolumns</i>, and <i>pixel_repn</i>. Otherwise, it creates a suitable destination image. In both cases, the destination image is returned.</p> <h2>RETURN VALUES</h2>
<p><b>VistaIOSelectDestImage</b> returns the destination image if an appropriate one exists or can be created; it returns <small><b>NULL</b></small> otherwise.</p> <h2>EXAMPLES</h2>
<p>There are two recipes for using <b>VistaIOSelectDestImage</b> in a routine that performs an image processing operation. One is suitable for operations that can be carried out with the same image serving as both the source and destination images (e.g., thresholding each pixel value). A routine performing such an operation has the form:</p>

<pre><b>VistaIOImage ProcessImage (src, dest, </b>...<b>)</b>
<b>VistaIOImage src, dest;</b>
<b>{</b>
<b>	VistaIOImage result;</b>
<b>	/* Establish a destination image, result: */</b>
<b>	result = VistaIOSelectDestImage (&quot;ProcessImage&quot;, dest, </b>...<b>);</b>
<b>	if (! result)</b>
<b>		return NULL;       /* dest has wrong properties */</b>
<b>	</b>Perform the operation<b></b>
<b>	/* On successful completion: */</b>
<b>	VistaIOCopyImageAttrs (src, result);</b>
<b>	return result;</b>
<b>	/* On failure: */</b>
<b>	if (result != dest)</b>
<b>		VistaIODestroyImage (result);</b>
<b>	return NULL;</b>
<b>}</b>
</pre>
<p>Another recipe is needed if the source and destination images must differ — i.e., if the operation's results cannot be stored directly back into the source image as they are being computed. (This might be the case, for example, if several source pixel values are needed to compute each destination pixel value.) The routine must ensure that a separate image is used to store the operation's result even when a single image is supplied as both the source and destination of the operation. It has this form:</p>

<pre><b>VistaIOImage ProcessImage (src, dest, </b>...<b>)</b>
<b>VistaIOImage src, dest;</b>
<b>{</b>
<b>	VistaIOImage result;</b>
<b>	/* Establish a destination image, result: */</b>
<b>	result = VistaIOSelectDestImage (&quot;ProcessImage&quot;, dest, </b>...<b>);</b>
<b>	if (! result)</b>
<b>		return NULL;       /* dest has wrong properties */</b>
<b>	if (src == dest)</b>
<b>		result = VistaIOCreateImage (</b>...<b>);</b>
<b>	</b>Perform the operation<b></b>
<b>	/* On successful completion: */</b>
<b>	if (src == dest) {</b>
<b>		VistaIOCopyImagePixels (result, dest, VistaIOAllBands);</b>
<b>		VistaIODestroyImage (result);</b>
<b>		return dest;</b>
<b>	} else {</b>
<b>		VistaIOCopyImageAttrs (src, result);</b>
<b>		return result;</b>
<b>	}</b>
<b>	/* On failure: */</b>
<b>	if (result != dest)</b>
<b>		VistaIODestroyImage (result);</b>
<b>	return NULL;</b>
<b>}</b>
</pre> <h2>SEE ALSO</h2>
<p><b>VistaIOImage</b>(3),</p>
 <h2>DIAGNOSTICS</h2>
<dl> 
<dt>``<i>Routine</i>: Destination image has <i>actual</i> <i>property</i>; <i>reqd</i> expected.''</dt> 
<dd><i>Property</i> is one of ``bands'', ``rows'', ``columns'', or ``pixels''. The destination image does not have the correct size or pixel representation. <i>Routine</i> will be the name supplied by the <i>routine</i> argument.</dd>
</dl> <h2>AUTHOR</h2>
<p>Art Pope &lt;pope@cs.ubc.ca&gt;</p>
<p>Adaption to vistaio: Gert Wollny &lt;gw.fossdev@gmail.com&gt;</p>
