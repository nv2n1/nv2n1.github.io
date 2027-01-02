---
title: "VistaIOImage(3)"
name: "vistaioimage"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vistaioimage/"
description: "VistaIOImage – image representation"
---

<p>VistaIOImage – image representation</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;vistaio.h&gt;
VistaIOImage image;</code></pre><h2>DESCRIPTION</h2> <h3>Introduction</h3>
<p>Vista represents an image as one or more two-dimensional arrays of pixel values. Each two-dimensional array, called a <i>band</i>, has the same size, which is expressed as a number of rows and a number of columns. Multiple bands may, for example, be used to represent multiple color components, multiple frames of a motion sequence, the real and imaginary components of a complex image, or some combination of these. Besides pixel data, an image may also has an arbitrary list of attributes associated with it.</p>
<p>An image in memory is referred to by the C pointer type <b>VistaIOImage</b>. In data files it's identified by the type name <b>image</b>, and in memory, by the <b>VistaIORepnKind</b> code <b>VistaIOImageRepn</b>. Since it is a standard object type with built-in support in the Vista library, images can be read from data files, written to data files, and manipulated as part of attribute lists by routines such as <b>VistaIOReadFile</b>(3), <b>VistaIOWriteFile</b>(3), and <b>VistaIOGetAttr</b>(3).</p> <h3>Creating and Destroying Images</h3>
<p>The following routines create and destroy images.</p>
<p><b>VistaIOImage VistaIOCreateImage (int <i>nbands</i>, int <i>nrows</i>,</b> <b>int <i>ncolumns</i>, VistaIOPixelRepn <i>pixel_repn</i>)</b></p>
<dl> 
 
<dd><b>VistaIOCreateImage</b> allocates memory for a new image with the specified numbers of bands, rows, and columns. Its pixel values are not initialized, and it is given an empty attribute list. The <i>pixel_repn</i> argument is described below, under ``Pixel Representation''. (See <b>VistaIOCreateImage</b>(3) for details.)</dd>
</dl>
<p><b>void VistaIODestroyImage (VistaIOImage <i>image</i>)</b></p>
<dl> 
 
<dd><b>VistaIODestroyImage</b> releases the memory occupied by <i>image</i>, including that occupied by its pixel data and attribute list.</dd>
</dl> <h3>Image Size</h3>
<p>An image's numbers of bands, row, and columns are sometimes abbreviated as <b>nbands</b>, <b>nrows</b>, and <b>ncolumns</b>. The following macros access those numbers.</p>
<p><b>int VistaIOImageNBands (VistaIOImage <i>image</i>)</b></p>
<p><b>int VistaIOImageNRows (VistaIOImage <i>image</i>)</b></p>
<p><b>int VistaIOImageNColumns (VistaIOImage <i>image</i>)</b></p>
<dl> 
 
<dd><b>VistaIOImageNBands</b>, <b>VistaIOImageNRows</b>, <b>VistaIOImageNColumns</b> return the number of bands, rows, and columns that <i>image</i> has.</dd>
</dl>
<p><b>int VistaIOImageNPixels (VistaIOImage <i>image</i>)</b></p>
<dl> 
 
<dd><b>VistaIOImageNPixels</b> returns the number of pixel values <i>image</i> has altogether (i.e., the product <b>nbands</b> * <b>nrows</b> * <b>ncolumns</b>).</dd>
</dl> <h3>Pixel Representation</h3>
<p>An image's pixel values may have any of the following types: <b>VistaIOBit</b>, <b>VistaIOUByte</b>, <b>VistaIOSByte</b>, <b>VistaIOShort</b>, <b>VistaIOLong</b>, <b>VistaIOFloat</b>, or <b>VistaIODouble</b>. VistaIOariables meant to hold pixel values or pointers to pixel values should be defined using these same types (rather than built-in C types such as <b>short</b> and <b>long</b>) to ensure software portability.</p>
<p>The following macros return information about an image's pixel representation:</p>
<p><b>VistaIORepnKind VistaIOPixelRepn (VistaIOImage <i>image</i>)</b></p>
<dl> 
 
<dd><b>VistaIOPixelRepn</b> returns a code indicating <i>image</i>'s pixel representation. If <i>image</i> has <b>VistaIOBit</b> pixels, for example, it returns <b>VistaIOBitRepn</b>.</dd>
</dl>
<p><b>size_t VistaIOPixelSize (VistaIOImage <i>image</i>)</b></p>
<dl> 
 
<dd><b>VistaIOPixelSize</b> returns the size, in bytes, used for storing a single pixel of <i>image</i> (i.e, a pixel within a single band, row, and column). This value depends on machine architecture.</dd>
</dl>
<p><b>int VistaIOPixelPrecision (VistaIOImage <i>image</i>)</b></p>
<dl> 
 
<dd><b>VistaIOPixelPrecision</b> returns the minimum size, in bits, needed for representing a single pixel of <i>image</i>. This value does not depend on machine architecture, but only on the kind of pixel value representation used by <i>image</i>. If <i>image</i> has <b>VistaIOBit</b> pixels, for example, this macro returns 1.</dd>
</dl>
<p><b>VistaIOStringConst VistaIOPixelRepnName (VistaIOImage <i>image</i>)</b></p>
<dl> 
 
<dd><b>VistaIOPixelRepnName</b> returns a string describing the type of pixel value representation used by <i>image</i>. For example, if <i>image</i> has <b>VistaIOBit</b> pixels, the string ``bit'' is returned.</dd>
</dl>
<p><b>VistaIODouble VistaIOPixelMaxValue (VistaIOImage <i>image</i>)</b></p>
<dl> 
 
<dd><b>VistaIOPixelMaxValue</b> returns the maximum value that a pixel of <i>image</i> may have. For example, if <i>image</i> has <b>VistaIOSByte</b> pixels, it returns 127.0.</dd>
</dl>
<p><b>VistaIODouble VistaIOPixelMinValue (VistaIOImage <i>image</i>)</b></p>
<dl> 
 
<dd><b>VistaIOPixelMinValue</b> returns the minimum value that a pixel of <i>image</i> may have. For example, if <i>image</i> has <b>VistaIOSByte</b> pixels, it returns -128.0.</dd>
</dl>
<p><b>size_t VistaIOImageSize (VistaIOImage <i>image</i>)</b></p>
<dl> 
 
<dd><b>VistaIOImageSize</b> returns the size, in bytes, of <i>image</i>'s block of pixel data, which contains the values of all pixels in all bands. This value depends on machine architecture.</dd>
</dl> <h3>Pixel VistaIOalues</h3>
<p>A particular pixel value is indexed by a band number, a row number, and a column number. Bands, rows, and columns are numbered consecutively from zero. Rows number down and columns number to the right so that row 0, column 0 is at the upper-left corner of the image.</p>
<p><b><i>type</i> VistaIOPixel (VistaIOImage <i>image</i>, int <i>band</i>,</b> <b>int <i>row</i>, int <i>column</i>, <i>type</i>)</b></p>
<dl> 
 
<dd><b>VistaIOPixel</b> accesses the pixel at a specified band, row and column in an image whose pixels are of a specified type. The pixel type, <i>type</i>, must be one of <b>VistaIOBit</b>, <b>VistaIOUByte</b>, <b>VistaIOSByte</b>, <b>VistaIOShort</b>, <b>VistaIOLong</b>, <b>VistaIOFloat</b>, or <b>VistaIODouble</b>. The macro may be used either as an rvalue (to fetch the pixel's value) or as an lvalue (to modify it or obtain its address). The ``EXAMPLES'' section, below, demonstrates its use as an rvalue.</dd>
</dl>
<p><b>VistaIOPointer VistaIOPixelPtr (VistaIOImage <i>image</i>, int <i>band</i>,</b> <b>int <i>row</i>, int <i>column</i>)</b></p>

<p><b>VistaIOPixelPtr</b> returns the address of a pixel specified by its band, row, and column coordinates. The pixel at that address can be fetched or modified by first coercing the pointer to the appropriate type for the pixel. For example:</p>

<pre><b>pixel = VistaIOPixelPtr (image, band, row, column);</b>
<b>if (VistaIOPixelRepn (image) == VistaIOBitRepn)</b></pre> <pre>* (VistaIOBit *) pixel = new_value;</pre> <pre>else ...</pre> 
<pre><b><i>type</i> ** VistaIOPixelArray (VistaIOImage <i>image</i>, <i>type</i>)</b></pre> <p><b>VistaIOPixelArray</b> returns a pointer that can be used to access any image pixel by indexing it first with the pixel's band number, then its row number, and then its column number. For example:</p> 
<pre><b>VistaIOUByte **pixels = VistaIOPixelArray (image, VistaIOUByte);</b>
<b>pixels[band][row][column] = new_value;</b></pre> <p><b>VistaIOPointer VistaIOImageData (VistaIOImage <i>image</i>)</b></p>
<dl> 
 
<dd><b>VistaIOImageData</b> returns a pointer to <i>image</i>'s block of pixel data. The block has the size <b>VistaIOImageSize (</b><i>image</i><b>)</b> bytes.</dd>
</dl> <h3>Other Image Attributes</h3>
<p>In addition to its pixel values an image may have any number of other attributes; they are represented as an attribute list.</p>
<p><b>VistaIOAttrList VistaIOImageAttrList (VistaIOImage <i>image</i>)</b></p> <p><b>VistaIOImageAttrList</b> is a macro for accessing the attribute list associated with an image. The macro may be used as an rvalue to reach attributes within the list:</p> 
<pre><b>VistaIOGetAttr (VistaIOImageAttrList (image), VistaIONameAttr, ...)</b></pre> <p>or as an lvalue to manipulate the entire list:</p> 
<pre><b>VistaIODestroyAttrList (VistaIOImageAttrList (image));</b>
<b>VistaIOImageAttrList (image) = VistaIOCopyAttrList (other_list);</b></pre>  <h3>Band Interpretation</h3>
<p>The bands of a multi-band image might represent the successive frames of a motion sequence, the left and right halves of a stereo pair, or the red, green, and blue channels of a color image. They might even represent a combination of such dimensions — for example, a stereo pair of color images. Because a great many different uses of the bands are possible, each image includes information describing how its bands are to be interpreted. This information assigns each band an interpretation in terms of four dimensions:</p> <dl> 
<dt><i>frame</i></dt> 
<dd>covers the various frames of a motion sequence</dd> 
<dt><i>viewpoint</i></dt> 
<dd>covers, for example, the left and right channels of a stereo pair</dd> 
<dt><i>color</i></dt> 
<dd>covers, for example, the red, green, and blue channels of a color image</dd> 
<dt><i>component</i></dt> 
<dd>covers, for example, the real and imaginary components of a complex image</dd>
</dl> <p>Although these four dimensions do not account for all conceivable ways one might wish to use the bands of a multi-band image, they do cover most cases. The scheme can usually be adapted to cover cases not explicitly handled. For example, a collection of images obtained under various lighting conditions could be represented by using the frame dimension to index the lighting condition.</p>
<p>Each image specifies the sizes of its four band interpretation dimensions. For a stereo pair of color images, for example, the size of the viewpoint dimension is two, the size of the color dimension is three, and the remaining dimensions have sizes of one. The dimension sizes are often abbreviated as <b>nframes</b>, <b>nviewpoints</b>, <b>ncolors</b>, and <b>ncomponents</b>. Their product should always equal the number of bands in the image. These macros exist for accessing the sizes:</p> <p><b>int VistaIOImageNFrames (VistaIOImage <i>image</i>)</b></p>
<p><b>int VistaIOImageNViewpoints (VistaIOImage <i>image</i>)</b></p>
<p><b>int VistaIOImageNColors (VistaIOImage <i>image</i>)</b></p>
<p><b>int VistaIOImageNComponents (VistaIOImage <i>image</i>)</b></p> <p>Each macro may be used as rvalue to obtain the size of a dimension, or as an lvalue to set it.</p>
<p>The four dimensions are mapped onto the single dimension, band, according to a particular ordering: component varies most rapidly, then color, then viewpoint, and finally frame. A macro is available for computing this mapping:</p> <p><b>int VistaIOBandIndex (VistaIOImage </b><i>image</i><b>, int </b><i>frame</i><b>, int </b><i>viewpoint</i><b>,</b> <b>int </b><i>color</i><b>, int </b><i>component</i><b>)</b></p> <p><b>VistaIOBandIndex</b> returns the index of the band that corresponds to a particular combination of frame, viewpoint, channel, and component indices.</p>
<p>An image's attribute list may include attributes indicating how the image employs the four band interpretation dimensions. One attribute for each dimension provides the first level of description. Its value is an integer code, with some standard codes defined for common uses. Below is a list of the four attributes and their standard values. Shown in are both the symbolic constants that can be used C programs to refer to the integer values, and (in parentheses) the keywords used to represent the values externally, in Vista data files.</p> <p><b>frame_interp</b>, which currently has no standard values defined for it</p>
<p><b>viewpoint_interp</b>, which has this standard value:</p> <dl> 
<dt><b>VistaIOBandInterpStereoPair</b> (<b>stereo_pair</b>)</dt> 
<dd>The two viewpoints represent (respectively) the left and right images of a stereo pair.</dd>
</dl> <p><b>color_interp</b>, which has these standard values:</p> <dl> 
<dt><b>VistaIOBandInterpRGB</b> (<b>rgb</b>)</dt> 
<dd>The three colors represent (respectively) red, green, and blue color channels.</dd>
</dl> <p><b>component_interp</b>, which has these standard values:</p> <dl> 
<dt><b>VistaIOBandInterpComplex</b> (<b>complex</b>)</dt> 
<dd>The two components represent (respectively) the real and imaginary components of a complex image.</dd> 
<dt><b>VistaIOBandInterpGradient</b> (<b>gradient</b>)</dt> 
<dd>There is a single component representing gradient magnitude, two components representing (respectively) the x (rightward) and y (upward) components of gradient, or three representing the x, y, and z (forward in band sequence) components of gradient.</dd> 
<dt><b>VistaIOBandInterpIntensity</b> (<b>intensity</b>)</dt> 
<dd>There is a single component representing image intensity. For integer pixel representations, pixel values normally span the range between zero and the maximum representable pixel values (e.g., [0,127] for <b>VistaIOSByte</b> pixels). For floating point pixel representations, pixel values normally span the range [-1,+1].</dd> 
<dt><b>VistaIOBandInterpOrientation</b> (<b>orientation</b>)</dt> 
<dd>There is a single component representing orientation. Pixel values express orientation in radians, counterclockwise from the direction of increasing column number (rightward).</dd>
</dl> <p>To prevent accidental misspellings of the attribute names you should use these symbolic constants:</p> 
<pre><b>#define VistaIOFrameInterpAttr &quot;frame_interp&quot;</b>
<b>#define VistaIOViewpointInterpAttr &quot;viewpoint_interp&quot;</b>
<b>#define VistaIOColorInterpAttr &quot;color_interp&quot;</b>
<b>#define VistaIOComponentInterpAttr &quot;component_interp&quot;</b>
</pre> <p>A dictionary, <b>VistaIOBandInterpDict</b>, defines the mapping between the band interpretation codes (e.g., <b>VistaIOBandInterpComplex</b>) and their keywords (e.g., <b>complex</b>):</p> <p><b>VistaIODictEntry VistaIOBandInterpDict[];</b></p> <p>For each of the four band interpretation dimensions there is a routine you can use to simultaneously check both the dimension's size and, if present, its interpretation attribute. The <b>VistaIOBandInterp</b>(3) man page describes the four routines.</p> <h3>Pixel Aspect Ratio</h3>
<p>Pixel aspect ratio is defined as the ratio of pixel width to pixel height. An image may include, on its attribute list, an attribute specifying this ratio as a floating point value. The attribute has the name <b>pixel_aspect_ratio</b> and a symbolic constant exists for referring to it:</p> 
<pre><b>#define VistaIOPixelAspectRatioAttr &quot;pixel_aspect_ratio&quot;</b></pre> <p>When the attribute is absent, a pixel aspect ratio of 1.0 is assumed.</p> <h3>Calling Conventions</h3>
<p>A Vista library routine that processes one image to produce another usually takes three or more arguments, like this:</p> <p><b>VistaIOImage VistaIOProcessImage (VistaIOImage <i>src</i>, VistaIOImage <i>dest</i>,</b> <b>VistaIOBand <i>band</i>)</b></p> <p>The first argument specifies the <i>source</i> image to be processed. The second specifies the <i>destination</i> image, to contain the result. You generally have three choices for how this destination image is provided:</p> <dl> 
<dt>a)</dt> 
<dd>you can have the routine create a destination image. If you pass <small><b>NULL</b></small> for <i>dest</i>, the routine will create and return a destination image that is appropriate for the source image and for the type of operation being performed on it:</dd>
</dl> <p><b>	dest = VistaIOProcessImage (src, NULL, band);</b></p> <dl> 
<dt>b)</dt> 
<dd>you can supply a destination image provided it has the correct properties (usually, an appropriate size and pixel representation):</dd>
</dl> 
<pre><b>	dest = VistaIOCreateImageLike (src);</b>
<b>	VistaIOProcessImage (src, dest, band);</b></pre> <dl> 
<dt>c)</dt> 
<dd>you can specify the same image as both source and destination, in which case the source pixel values will be replaced by destination pixel values. This choice is only available for operations where the source and destination images have the same size and pixel representation.</dd>
</dl> <p><b>	VistaIOProcessImage (src, src, band);</b></p> <p>In all cases, the routine will return the destination image if successful, and <small><b>NULL</b></small> otherwise. Moreover, if <small><b>NULL</b></small> is returned, the routine will already have called <b>VistaIOWarning</b>(3) to issue a warning message describing the problem.</p>
<p>The third argument to most image processing routines, <i>band</i>, may specify a particular band of the source image to be processed; or it may be the constant <b>VistaIOAllBands</b> (defined as -1) to indicate that all bands of the source image are to be processed. When a particular band is specified, <i>band</i> must be at least 0 and less than the number of bands in the source image; the destination image will usually have a single band to contain the result. When <b>VistaIOAllBands</b> is specified, the destination image will usually have the same number of bands as the source image.</p>
<p>Normally a routine will copy the source image's attribute list to the destination image, replacing any attributes the destination image had already. The sizes of the four band interpretation dimensions (<b>nframes</b>, <b>nviewpoints</b>, etc.) are also copied. When appropriate, however, a routine may delete or modify the attributes and dimensional sizes as it copies them from source to destination. For example, a routine that converts an RGB color image to a grey-scale one (<b>VistaIORGBImageToGray</b>(3)) expects a source image with the properties <b>ncolors: 3</b> and <b>color_interp: rgb</b>; the destination image it produces has <b>ncolors: 1</b> and no <b>color_interp</b> attribute.</p> <h3>Image Representation in Memory</h3>
<pre>typedef struct {
</pre> <pre><b>int nbands;	/* number of bands */</b>
<b>int nrows;	/* number of rows */</b>
<b>int ncolumns;	/* number of columns */</b>
<b>VistaIORepnKind pixel_repn;	/* representation of pixel values */</b>
<b>unsigned long flags;	/* various flags */</b>
<b>VistaIOAttrList attributes;	/* list of other image attributes */</b>
<b>VistaIOPointer data;	/* array of image pixel values */</b>
<b>VistaIOPointer *row_index;	/* ptr to first pixel of each row */</b>
<b>VistaIOPointer *band_index;	/* ptr to first row of each band */</b>
<b>int nframes;	/* number of motion frames */</b>
<b>int nviewpoints;	/* number of camera viewpoints */</b>
<b>int ncolors;	/* number of color channels */</b>
<b>int ncomponents;	/* number of vector components */</b>
</pre> <pre><b>} VistaIOImageRec, *VistaIOImage;</b>
</pre>
<p>An image is represented in memory by a value of type <b>VistaIOImage</b>, which points to a <b>VistaIOImageRec</b> structure. Programmers using images will usually not need to access this structure's fields directly from their code since there are Vista library routines and macros available for most purposes. However, when debugging, one may occasionally need to examine a <b>VistaIOImageRec</b> structure's fields directly. The following paragraphs describe the fields.</p>
<p>The <b>nbands</b>, <b>nrows</b>, and <b>ncolumns</b> fields of the structure describe how many bands, rows, and columns the image has. Its <b>pixel_repn</b> field specifies how the image's pixel values are represented; it contains one of the constants <b>VistaIOBitRepn</b>, <b>VistaIOUByteRepn</b>, <b>VistaIOSByteRepn</b>, <b>VistaIOShortRepn</b>, <b>VistaIOLongRepn</b>, <b>VistaIOFloatRepn</b>, or <b>VistaIODoubleRepn</b>. Its <b>attributes</b> field contains the list of attributes associated with the image.</p>
<p>An image's pixel values are stored in a contiguous block of memory where they are arranged as follows. Within each band pixel values are ordered, beginning with the pixel at row 0, column 0, proceeding to row 0, column 1, etc., and ending with the highest numbered row and column. Each band's array of pixel values occupies a separate block of memory, and these blocks are arranged contiguously. All of band 0's pixel values are first, followed by all of band 1's, etc. In summary, pixel values are ordered by band, then by row within each band, and then by column. The pixel values themselves are of type <b>VistaIOBit</b><b>, </b><b>VistaIOUByte</b><b>, ..., or </b><b>VistaIODouble</b><b>.</b></p>
<p>The <b>data</b> field of a <b>VistaIOImageRec</b> points to the block of memory containing pixel values. The <b>row_index</b> field points to a vector of pointers to the first pixel value of each row within each band; this vector is of length (<b>nbands</b> * <b>nrows</b>) and it is indexed by an expression of the form (<i>band</i> * <b>nrows</b> + <i>row</i>). The <b>band_index</b> field points to a vector of pointers to the first <b>row_index</b> entry of each band; this vector is of length <b>nbands</b> and it is indexed by band number.</p>
<p>Individual bits of a <b>VistaIOImageRec</b>'s <b>flags</b> field are used to denote various things. One bit is currently defined:</p>
<dl> 
<dt><b>VistaIOImageSingleAlloc</b></dt> 
<dd>This bit, if nonzero, indicates that the <b>VistaIOImageRec</b>, the block of pixel values, the row index, and the band index were all obtained with a single call to <b>VistaIOMalloc</b>(3). If the bit is zero, these things were allocated separately and therefore they must be released separately.</dd>
</dl>
<p>The <b>nframes</b>, <b>nviewpoints</b>, <b>ncolors</b>, and <b>ncomponents</b> fields describe the number of motion frames, camera positions, color channels, and vector components that the image's various bands represent. Together they should account for all bands of the image — i.e., their product should equal <b>nbands</b>. The image's bands are ordered according to these fields, with component index incrementing most rapidly and frame index incrementing least rapidly.</p> <h3>Image Representation in a File</h3>
<pre><b></b><i>attribute-name</i><b>: image {</b></pre> <pre>nbands: <i>nbands</i>
nrows: <i>nrows</i>
ncolumns: <i>ncolumns</i>
repn: <i>pixel-representation</i>
nframes: <i>nframes</i>
nviewpoints: <i>nviewpoints</i>
ncolors: <i>ncolors</i>
ncomponents: <i>ncomponents</i>
data: <i>data-offset</i>
length: <i>data-length</i>
<i>other attributes</i></pre> <pre>}</pre>
<pre><i>pixel-representation</i> ::= </pre> <pre><b>bit</b> | <b>ubyte</b> | <b>sbyte</b> | <b>short</b> | <b>long</b> | <b>float</b> | <b>double</b></pre> 
<p>An image is represented in a Vista data file as an attribute. The attribute's value is an object of type <b>image</b> containing the following attributes in any order:</p> <dl> 
<dt><b>nbands</b></dt> 
<dd>an integer-valued attribute specifying the number of bands in the image.</dd> 
<dt><b>nrows</b></dt> 
<dd>an integer-valued attribute specifying the number of rows in the image.</dd> 
<dt><b>ncolumns</b></dt> 
<dd>an integer-valued attribute specifying the number of columns in the image.</dd> 
<dt><b>repn</b></dt> 
<dd>a string-valued attribute specifying the image's pixel value representation with one of the following keywords: <b>bit</b>, <b>ubyte</b>, <b>sbyte</b>, <b>short</b>, <b>long</b>, <b>float</b>, or <b>double</b>.</dd> 
<dt><b>nframes</b></dt> 
<dd>an integer-valued attribute specifying the number of motion frames represented by the image's bands.</dd> 
<dt><b>nviewpoints</b></dt> 
<dd>an integer-valued attribute specifying the number of camera viewpoints represented by the image's bands.</dd> 
<dt><b>ncolors</b></dt> 
<dd>an integer-valued attribute specifying the number of color channels represented by the image's bands.</dd> 
<dt><b>ncomponents</b></dt> 
<dd>an integer-valued attribute specifying the number of vector components represented by the image's bands.</dd> 
<dt><b>data</b></dt> 
<dd>an integer-valued attribute specifying the offset of the image's pixel data within the binary data section of the file</dd> 
<dt><b>length</b></dt> 
<dd>an integer-valued attribute specifying the size, in bytes, of the image's pixel data</dd>
</dl> <p>An <b>nbands</b>, <b>nframes</b>, <b>nviewpoints</b>, <b>ncolors</b>, or <b>ncomponents</b> attribute may be omitted if its value is 1. Moreover, the <b>image</b> object's attribute list may contain any other attributes associated with the image. See, for example, the data file listed under ``EXAMPLES'', below.</p> <h3>Pixel Representation in a File</h3>
<p>Image pixel values are represented in binary form in the binary data section of a file. They occupy a contiguous block in which pixel values are ordered by band, row, and column, as in memory.</p>
<p>Single-bit pixel values are packed eight to a byte, beginning with the most-significant bit of each byte. Pixel values of more than 8 bits are packed into multiple bytes, beginning with the most-significant byte of the pixel value. Consecutive pixel values are packed together, without intervening bits for padding or alignment. If necessary, however, the entire block of pixel values is padded so that its length is a multiple of 8 bits.</p>
<p>Each kind of pixel is represented as follows in the Vista data file:</p> <dl> 
<dt><b>VistaIOBit</b></dt> 
<dd>as a 1-bit unsigned integer</dd> 
<dt><b>VistaIOUByte</b></dt> 
<dd>as an 8-bit unsigned integer</dd> 
<dt><b>VistaIOSByte</b></dt> 
<dd>as an 8-bit two's-complement integer</dd> 
<dt><b>VistaIOShort</b></dt> 
<dd>as a 16-bit two's-complement integer</dd> 
<dt><b>VistaIOLong</b></dt> 
<dd>as a 32-bit two's-complement integer</dd> 
<dt><b>VistaIOFloat</b></dt> 
<dd>as a 32-bit IEEE floating-point number</dd> 
<dt><b>VistaIODouble</b></dt> 
<dd>as a 64-bit IEEE floating point number</dd>
</dl> <p>Note that a pixel's representation in a Vista data file is independent of the form it takes when stored in memory on any particular machine. Thus a <b>VistaIOBit</b> pixel may occupy 8 bits in the main memory of a Sun SPARCstation 32 bits on a Cray machine, but it always occupies a single bit in a Vista data file.</p> <h2>EXAMPLES</h2>
<p>This code fragment sets all pixels with 1 in a one-band image of single-bit pixels:</p>

<p><b>for (i = 0; i &lt; VistaIOImageNRows (image); i++)</b></p><p>for (j = 0; j &lt; VistaIOImageNColumns (image); j++)</p><p>VistaIOPixel (image, 0, i, j, VistaIOBit) = 1;</p><p>The previous example may be made more efficient by avoiding the repeated computation of pixel addresses:</p>

<p><b>VistaIOBit *p = &amp; VistaIOPixel (image, 0, 0, 0, VistaIOBit);</b></p><p><b>for (i = 0; i &lt; VistaIOImageNPixels (image); i++)</b></p>
<p>*p++ = 1;</p> <p>This code fragment creates an image of complex pixel values:</p>

<p><b>image = VistaIOCreateImage (2, 256, 256, VistaIOFloatRepn);</b></p><p><b>VistaIOImageNFrames (image) = VistaIOImageNViewpoints (image) =</b> <b>VistaIOImageNColors (image) = 1;</b></p>
<p><b>VistaIOImageNComponents (image) = 2;</b></p>
<p><b>VistaIOSetAttr (VistaIOImageAttrList (image), VistaIOComponentInterpAttr,</b> <b>NULL, VistaIOLongRepn, (VistaIOLong) VistaIOBandInterpComplex);</b></p> <p>Here is an example of a Vista data file containing two images:</p>
 <pre><b>V-data 2 {</b></pre> <pre>one: image {</pre> <pre>nbands: 2
nrows: 256
ncolumns: 256
ncomponents: 2
component_interp: complex
repn: float
data: <i>offset of first image's pixel values</i>
length: 524288
name: &quot;UFO sighted over VistaIOancouver&quot;
pixel_aspect_ratio: 1.25</pre> <pre>}
two: image {</pre> <pre>nrows: 32
ncolumns: 32
repn: ubyte
data: <i>offset of second image's pixel values</i>
length: 128
name: &quot;UFO icon&quot;</pre> <pre>}</pre> <pre>}
^L
<i>first image's pixel values</i>
<i>second image's pixel values</i></pre> <h2>SEE ALSO</h2>
<p><b>VistaIOattribute</b>(3)</p>
 <h2>AUTHOR</h2>
<p>Art Pope &lt;pope@cs.ubc.ca&gt;</p>
<p>Adaption to vistaio: Gert Wollny &lt;gw.fossdev@gmail.com&gt;</p> <h2>LIST OF ROUTINES</h2>
<p>The following table summarizes the Vista library routines that operate on images. Many of these routine are documented elsewhere, by a section 3 man page named for the routine.</p>
<p>For creating and destroying images in memory:</p> <dl> 
<dt><b>VistaIOCreateImage</b></dt> 
<dd>Create an image.</dd> 
<dt><b>VistaIOCreateImageLike</b></dt> 
<dd>Create one image like another.</dd> 
<dt><b>VistaIODestroyImage</b></dt> 
<dd>Release memory occupied by an image.</dd>
</dl> <p>For fetching and storing pixel values:</p> <dl> 
<dt><b>VistaIOGetPixel</b></dt> 
<dd>Fetch a pixel value with any pixel representation.</dd> 
<dt><b>VistaIOSetPixel</b></dt> 
<dd>Store a pixel value with any pixel representation.</dd> 
<dt><b>VistaIOSelectBand</b></dt> 
<dd>Select bands of image pixels for processing.</dd> 
<dt><b>VistaIOSelectDestIamge</b></dt> 
<dd>Select a destination for an image processing operation.</dd>
</dl> <p>For getting band interpretation information:</p> <dl> 
<dt><b>VistaIOImageFrameInterp</b></dt> 
<dd>Report meaning of frame dimension.</dd> 
<dt><b>VistaIOImageColorInterp</b></dt> 
<dd>Report meaning of color dimension.</dd> 
<dt><b>VistaIOImageComponentInterp</b></dt> 
<dd>Report meaning of component dimension.</dd> 
<dt><b>VistaIOImageViewpointInterp</b></dt> 
<dd>Report meaning of viewpoint dimension.</dd>
</dl> <p>For reading and writing images:</p> <dl> 
<dt><b>VistaIOReadImages</b></dt> 
<dd>Read a set of images from a data file.</dd> 
<dt><b>VistaIOReadPlain</b></dt> 
<dd>Read an image in Vista plain file format.</dd> 
<dt><b>VistaIOReadPnm</b></dt> 
<dd>Read an image in Portable Anymap (PNM) format.</dd> 
<dt><b>VistaIOReadUbcIff</b></dt> 
<dd>Read an image in UBC image file format.</dd> 
<dt><b>VistaIOWriteImages</b></dt> 
<dd>Write a set of images to a data file.</dd> 
<dt><b>VistaIOWriteUbcIff</b></dt> 
<dd>Write an image in UBC image file format.</dd>
</dl> <p>For comparing images:</p> <dl> 
<dt><b>VistaIOSameImageRange</b></dt> 
<dd>Test whether two images have the same size and pixel representation.</dd> 
<dt><b>VistaIOSameImageSize</b></dt> 
<dd>Test whether two images have the same size.</dd>
</dl> <p>For copying images:</p> <dl> 
<dt><b>VistaIOCombineBands</b></dt> 
<dd>Copy selected bands of pixel values from various source images to a single destination image.</dd> 
<dt><b>VistaIOCopyBand</b></dt> 
<dd>Copy one or all bands of pixel values from one image to another.</dd> 
<dt><b>VistaIOCopyImage</b></dt> 
<dd>Copy one image to another.</dd> 
<dt><b>VistaIOCopyImageAttrs</b></dt> 
<dd>Copy one image's attributes to another.</dd> 
<dt><b>VistaIOCopyImagePixels</b></dt> 
<dd>Copy one image's pixel values to another.</dd>
</dl> <p>For converting an image's pixel representation:</p> <dl> 
<dt><b>VistaIOConvertImageCopy</b></dt> 
<dd>Convert an image's pixel representation while simply copying pixel values.</dd> 
<dt><b>VistaIOConvertImageLinear</b></dt> 
<dd>Convert an image's pixel representation using some linear mapping of pixel values.</dd> 
<dt><b>VistaIOConvertImageOpt</b></dt> 
<dd>Convert an image's pixel representation while mapping the actual range of source pixel values to the full range of possible destination pixel values.</dd> 
<dt><b>VistaIOConvertImageRange</b></dt> 
<dd>Convert an image's pixel representation while mapping the full range of possible source pixel values to the full range of possible destination pixel values.</dd>
</dl> <p>For rotating or transposing an image:</p> <dl> 
<dt><b>VistaIOFlipImage</b></dt> 
<dd>Flip an image horizontally or vertically.</dd> 
<dt><b>VistaIORotateImage</b></dt> 
<dd>Rotate an image by any angle.</dd> 
<dt><b>VistaIOTransposeImage</b></dt> 
<dd>Transpose the rows and columns of an image.</dd>
</dl> <p>For changing the size of an image:</p> <dl> 
<dt><b>VistaIOCropImage</b></dt> 
<dd>Extract a rectangular region from an image.</dd> 
<dt><b>VistaIOExpandImage</b><b></b></dt> 
<dd>Increase the size of an image by an integer factor.</dd> 
<dt><b>VistaIOReduceImage</b><b></b></dt> 
<dd>Decrease the size of an image by an integer factor.</dd> 
<dt><b>VistaIOScaleImage</b><b></b></dt> 
<dd>Scale the size of an image, up or down, by any factor.</dd>
</dl> <p>For filtering and transforming images:</p> <dl> 
<dt><b>VistaIOAdjustImage</b></dt> 
<dd>Adjust image brightness and/or contrast.</dd> 
<dt><b>VistaIOCanny</b></dt> 
<dd>Detect edges in an image using a Canny operator.</dd> 
<dt><b>VistaIOConvolveImage</b></dt> 
<dd>Convolve an image with a mask.</dd> 
<dt><b>VistaIOGaussianConvolveImage</b></dt> 
<dd>Convolve an image with a Gaussian filter or its derivative.</dd> 
<dt><b>VistaIOImageFFT</b></dt> 
<dd>Compute a forward or inverse Fourier transform.</dd> 
<dt><b>VistaIOImageGradient</b></dt> 
<dd>Compute the horizontal and vertical components of image gradient.</dd> 
<dt><b>VistaIOImageOp</b></dt> 
<dd>Perform an arithmetic or logical operation on an image's pixel values.</dd> 
<dt><b>VistaIOInvertImage</b></dt> 
<dd>Invert an image's pixel values, swapping black and white.</dd> 
<dt><b>VistaIOLinkImage</b></dt> 
<dd>Create an edge set by linking connected, non-zero image pixels.</dd> 
<dt><b>VistaIONegateImage</b></dt> 
<dd>Negate an image's pixel values.</dd> 
<dt><b>VistaIOZeroCrossings</b></dt> 
<dd>Mark the zero crossings in an image.</dd>
</dl> <p>For computing image statistics:</p> <dl> 
<dt><b>VistaIOImageStats</b></dt> 
<dd>Compute the minimum, maximum, mean, and variance of an image's pixel values.</dd>
</dl> <p>For working with complex images:</p> <dl> 
<dt><b>VistaIOBuildComplexImage</b></dt> 
<dd>Build a complex image from separate images of real and imaginary components.</dd> 
<dt><b>VistaIOImageMagnitude</b></dt> 
<dd>Compute the magnitude of a complex image.</dd> 
<dt><b>VistaIOImagePhase</b></dt> 
<dd>Compute the phase of a complex image, or the gradient direction of a two-component gradient image.</dd>
</dl> <p>For displaying or rendering images:</p> <dl> 
<dt><b>VistaIOImageBandToPS</b></dt> 
<dd>Render an image band using PostScript.</dd> 
<dt><b>VistaIORGBImageToPS</b></dt> 
<dd>Render an RGB color image using PostScript.</dd> 
<dt><b>VistaIOImageView</b></dt> 
<dd>An X Toolkit widget for displaying an image.</dd> 
<dt><b>VistaIOImageWindowSize</b></dt> 
<dd>Compute appropriate window dimensions for displaying an image.</dd>
</dl> <p>For filling images with patterns:</p> <dl> 
<dt><b>VistaIOFillImage</b></dt> 
<dd>Fill an image with a constant pixel value.</dd> 
<dt><b>VistaIORampImage</b></dt> 
<dd>Fill an image with an intensity ramp.</dd> 
<dt><b>VistaIOSineGratingImage</b></dt> 
<dd>Fill an image with a sine grating.</dd> 
<dt><b>VistaIOZonePlateImage</b></dt> 
<dd>Fill an image with a zone plate pattern.</dd> 
<dt><b>VistaIOBilinearNoiseImage</b></dt> 
<dd>Fill an image with a random mixture of two pixel values.</dd> 
<dt><b>VistaIONormalNoiseImage</b></dt> 
<dd>Fill an image with pixel values drawn from a normal distribution.</dd> 
<dt><b>VistaIOUniformNoiseImage</b></dt> 
<dd>Fill an image with pixel values drawn from a uniform distribution.</dd>
</dl> <p>Miscellaneous:</p> <dl> 
<dt><b>VistaIOOptFlowWLS</b></dt> 
<dd>compute optical flow by weighted least squares.</dd>
</dl>
