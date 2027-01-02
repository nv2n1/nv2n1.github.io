---
title: "blt::bitmap(3)"
name: "blt-bitmap"
section: "3"
letter: "b"
url: "/docs/linux/man/3-blt-bitmap/"
description: "bitmap – Define a new bitmap from a Tcl script"
---

<p>bitmap – Define a new bitmap from a Tcl script</p> <h2>SYNOPSIS</h2>
<p>bitmap define bitmapName data ?option value?...</p><p>bitmap compose bitmapName text ?option value?...</p><p>bitmap exists bitmapName</p><p>bitmap source bitmapName</p><p>bitmap data bitmapName</p><p>bitmap height bitmapName</p><p>bitmap width bitmapName</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The <b>bitmap</b> command lets you create new bitmaps directly from your Tcl script. The bitmap can be specified as a list of data or a text string which is converted into a bitmap. You can arbitrarily scale or rotate the bitmap too.</p> <h2>INTRODUCTION</h2>
<p>Bitmaps are commonly used within Tk. In label and button widgets, you display bitmaps them instead of text strings and in the canvas and text widgets, they're used for stippling. But Tk let's you can create new bitmaps only by reading the bitmap data from a file. This makes bitmaps cumbersome to manage, especially in packaging the program as a <b>wish</b> script, since each bitmap must be its own file. It would be nicer if you could create new bitmaps directly from your Tcl script.</p>
<p>The <b>bitmap</b> command lets you do just that. You can specify the bitmap as in various formats (such as the X11 bitmap format). You can also compose a bitmap from a text string. The <b>bitmap</b> command also lets you and arbitrarily rotate or scale the bitmap. For example, you could use this to create button widgets with the text label rotated 90 degrees.</p> <h2>EXAMPLE</h2>
<p>&lt;&lt;&lt;&lt;&lt;&lt;&lt; bitmap.mann You can define a new bitmap with the <b>define</b> operation. For example, let's say you are using the X11 bitmap &quot;gray1&quot;. Normally to use it, you would specify the location of the file.</p> <pre>
label .l -bitmap @/usr/X11R6/include/X11/bitmaps/gray1</pre> <p>But you can simply cut and paste the contents of &quot;gray1&quot; into the <b>bitmap</b> command.</p> <pre>
bitmap define gray1 {
    #define gray1_width 2
    #define gray1_height 2
    static char gray1_bits[] = {
       0x01, 0x02};
}
label .l -bitmap gray1</pre> <p>Tk will recognize &quot;gray1&quot; as a bitmap which can now be used with any widget that accepts bitmaps.</p> <pre>
.barchart element configure elem1 -stipple gray1</pre> <p>The bitmap data can be specified in a multitude of forms. The following commands are all equivalent.</p> <pre>
bitmap define gray1 {
    #define gray1_width 2
    #define gray1_height 2
    static char gray1_bits[] = {
       0x01, 0x02};
}
bitmap define gray1 { { 2 2 } { 0x01, 0x02 } }
bitmap define gray1 { { 2 2 } { 0x01 0x02 } }
bitmap define gray1 { { 2 2 } { 1 2 } }</pre> <p>Either the data is in the standard X11 bitmap form, or it's a list of two lists. The first list contains the height and width of the bitmap. The second list is the bitmap source data. Each element of that list is an hexadecimal number specifying which pixels are foreground (1) and which are background (0) of the bitmap. Note that the format of the source data is exactly that of the XBM format.</p>
<p>You can scale or rotate the bitmap as you create it, by using the <b>-scale</b> or<b>-rotate</b> options.</p> <pre>
bitmap define gray1 {
    #define gray1_width 2
    #define gray1_height 2
    static char gray1_bits[] = {
       0x01, 0x02};
} -scale 2.0 -rotate 90.0</pre> <p>In addition, you can compose bitmaps from text strings. This makes it easy to create rotated buttons or labels. The text string can have multi-line.</p> <pre>
bitmap compose rot_text &quot;This is rotated\ntext&quot; \
	-rotate 90.0 -font fixed</pre> <p>There are also a number of ways to query bitmaps. This isn't limited to bitmaps that you create, but any bitmap.</p> <pre>
bitmap exists rot_text
bitmap width rot_text
bitmap height rot_text
bitmap data rot_text
bitmap source rot_text</pre> <p>The <b>exists</b> operation indicates if a bitmap by that name is defined. You can query the dimensions of the bitmap using the <b>width</b> and <b>height</b> operations. The <b>data</b> operation returns the list of the data used to create the bitmap. For example, you could query the data of a bitmap and <b>send</b> it across the network to another Tk application.</p> <pre>
set data [bitmap data @/usr/X11R6/include/X11/bitmaps/ghost.xbm]
send {wish #2} bitmap define ghost $data</pre>  <h2>OPERATIONS</h2>
<p>The following operations are available for <b>bitmap</b>:</p>
<dl> 
<dt><b>bitmap compose </b><i>bitmapName text </i>?<i>option value</i>?...</dt> 
<dd>Creates a bitmap <i>bitmapName</i> from the text string <i>text</i>. A bitmap <i>bitmapName</i> can not already exist. The following options are available.</dd>
</dl> <dl> 
<dt><b>-font </b><i>fontName</i></dt> 
<dd>Specifies a font to use when drawing text into the bitmap. If this option isn't specified then <i>fontName</i> defaults to <b>*-Helvetica-Bold-R-Normal-*-140-*</b>.</dd> 
<dt><b>-rotate </b><i>theta</i></dt> 
<dd>Specifies the angle of rotation of the text in the bitmap. <i>Theta</i> is a real number representing the angle in degrees. It defaults to <b>0.0</b> degrees.</dd> 
<dt><b>-scale </b><i>value</i></dt> 
<dd>Specifies the scale of the bitmap. <i>Value</i> is a real number representing the scale. A scale of 1.0 indicates no scaling is necessary, while 2.0 would double the size of the bitmap. There is no way to specify differents scales for the width and height of the bitmap. The default scale is <b>1.0</b>.</dd>
</dl> <dl> 
<dt><b>bitmap data </b><i>bitmapName</i></dt> 
<dd>Returns a list of both the dimensions of the bitmap <i>bitmapName</i> and its source data.</dd> 
<dt><b>bitmap define </b><i>bitmapName data</i> ?<i>option value</i>?...</dt> 
<dd>Associates <i>bitmapName</i> with in-memory bitmap data so that <i>bitmapName</i> can be used in later calls to <b>Tk_GetBitmap</b>. The <i>bitmapName</i> argument is the name of the bitmap; it must not previously have been defined in either a call to Tk_DefineBitmap or <b>bitmap</b>. The argument <i>data</i> describes the bitmap to be created. It is either the X11 bitmap format (a C structure) or a list of two lists: the dimensions and source data. The dimensions are a list of two numbers which are the width and height of the bitmap. The source data is a list of hexadecimal values in a format similar to the X11 or X10 bitmap format. The values may be optionally separated by commas and do not need to be prefixed with &quot;0x&quot;. The following options are available.</dd>
</dl> <dl> 
<dt><b>-rotate </b><i>theta</i></dt> 
<dd>Specifies how many degrees to rotate the bitmap. <i>Theta</i> is a real number representing the angle. The default is <b>0.0</b> degrees.</dd> 
<dt><b>-scale </b><i>value</i></dt> 
<dd>Specifies how to scale the bitmap. <i>Value</i> is a real number representing the scale. A scale of 1.0 indicates no scaling is necessary, while 2.0 would double the size of the bitmap. There is no way to specify differents scales for the width and height of the bitmap. The default scale is <b>1.0</b>.</dd>
</dl> <dl> 
<dt><b>bitmap exists </b><i>bitmapName</i></dt> 
<dd>Returns <b>1</b> if a bitmap <i>bitmapName</i> exists, otherwise <b>0</b>.</dd> 
<dt><b>bitmap height </b><i>bitmapName</i></dt> 
<dd>Returns the height in pixels of the bitmap <i>bitmapName</i>.</dd> 
<dt><b>bitmap source </b><i>bitmapName</i></dt> 
<dd>Returns the source data of the bitmap <i>bitmapName</i>. The source data is a list of the hexadecimal values.</dd> 
<dt><b>bitmap width </b><i>bitmapName</i></dt> 
<dd>Returns the width in pixels of the bitmap <i>bitmapName</i>.</dd>
</dl> <h2>LIMITATIONS</h2>
<p>Tk currently offers no way of destroying bitmaps. Once a bitmap is created, it exists until the application terminates.</p> <h2>KEYWORDS</h2>
<p>bitmap</p>
