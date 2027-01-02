---
title: "Image::Base(3)"
name: "image-base"
section: "3"
letter: "i"
url: "/docs/linux/man/3-image-base/"
description: "Image::Base – base class for loading, manipulating and saving images."
---

<p>Image::Base – base class for loading, manipulating and saving images.</p> <h2>SYNOPSIS</h2>
<pre><code> # base class only
 package My::Image::Class;
 use base 'Image::Base';</code></pre><h2>DESCRIPTION</h2>
<p>This is a base class for image. It shouldn't be used directly. Known inheritors are &quot;Image::Xbm&quot; and &quot;Image::Xpm&quot; and in see &quot;SEE ALSO&quot; below.</p>

<pre>    use Image::Xpm ;
    my $i = Image::Xpm-&gt;new( -file =&gt; 'test.xpm' ) ;
    $i-&gt;line( 1, 1, 3, 7, 'red' ) ;
    $i-&gt;ellipse( 3, 3, 6, 7, '#ff00cc' ) ;
    $i-&gt;rectangle( 4, 2, 9, 8, 'blue' ) ;
</pre>
<p>Subclasses like &quot;Image::Xpm&quot; and &quot;Image::Xbm&quot; are stand-alone Perl code implementations of the respective formats. They're good for drawing and manipulating image files with a modest amount of code and dependencies.</p>
<p>Other inheritors like &quot;Image::Base::GD&quot; are front-ends to big image libraries. They can be handy for pointing generic &quot;Image::Base&quot; style code at a choice of modules and supported file formats. Some inheritors like &quot;Image::Base::X11::Protocol::Drawable&quot; even go to a window etc for direct display.</p> <h3>More Methods</h3>
<p>If you want to create your own algorithms to manipulate images in terms of (x,y,colour) then you could extend this class (without changing the file), like this:</p>

<pre>    # Filename: mylibrary.pl
    package Image::Base ; # Switch to this class to build on it.
    
    sub mytransform {
        my $self  = shift ;
        my $class = ref( $self ) || $self ;
        # Perform your transformation here; might be drawing a line or filling
        # a rectangle or whatever... getting/setting pixels using $self-&gt;xy().
    }
    package main ; # Switch back to the default package.
</pre>
<p>Now if you &quot;require&quot; mylibrary.pl after you've &quot;use&quot;d Image::Xpm or any other Image::Base inheriting classes then all these classes will inherit your mytransform() method.</p> <h2>FUNCTIONS</h2> <h3><b>new_from_image()</b></h3>
<pre>    my $bitmap = Image::Xbm-&gt;new( -file =&gt; 'bitmap.xbm' ) ;
    my $pixmap = $bitmap-&gt;new_from_image( 'Image::Xpm', -cpp =&gt; 1 ) ;
    $pixmap-&gt;save( 'pixmap.xpm' ) ;
</pre>
<p>Note that the above will only work if you've installed Image::Xbm and Image::Xpm, but will work correctly for any image object that inherits from Image::Base and respects its API.</p>
<p>You can use this method to transform an image to another image of the same type but with some different characteristics, e.g.</p>

<pre>    my $p = Image::Xpm-&gt;new( -file =&gt; 'test1.xpm' ) ;
    my $q = $p-&gt;new_from_image( ref $p, -cpp =&gt; 2, -file =&gt; 'test2.xpm' ) ;
    $q-&gt;save ;
</pre> <h3><b>line()</b></h3>
<pre>    $i-&gt;line( $x0, $y0, $x1, $y1, $colour ) ;
</pre>
<p>Draw a line from point ($x0,$y0) to point ($x1,$y1) in colour $colour.</p>

<pre>                ***                         
           *****                            
       ****                                 
    ***
</pre> <h3><b>ellipse()</b></h3>
<pre>    $i-&gt;ellipse( $x0, $y0, $x1, $y1, $colour ) ;
    $i-&gt;ellipse( $x0, $y0, $x1, $y1, $colour, $fill ) ;
</pre>
<p>Draw an oval enclosed by the rectangle whose top left is ($x0,$y0) and bottom right is ($x1,$y1) using a line colour of $colour. If optional argument $fill is true then the ellipse is filled.</p>

<pre>       *********                            
     **         **                          
    *             *                         
     **         **                          
       *********
</pre> <h3><b>rectangle()</b></h3>
<pre>    $i-&gt;rectangle( $x0, $y0, $x1, $y1, $colour ) ;
    $i-&gt;rectangle( $x0, $y0, $x1, $y1, $colour, $fill ) ;
</pre>
<p>Draw a rectangle whose top left is ($x0,$y0) and bottom right is ($x1,$y1) using a line colour of $colour. If $fill is true then the rectangle will be filled.</p>

<pre>    ***************                         
    *             *                         
    *             *                         
    *             *                         
    ***************
</pre> <h3><b>diamond()</b></h3>
<pre>    $i-&gt;diamond( $x0, $y0, $x1, $y1, $colour ) ;
    $i-&gt;diamond( $x0, $y0, $x1, $y1, $colour, $fill ) ;
</pre>
<p>Draw a diamond shape within the rectangle top left ($x0,$y0) and bottom right ($x1,$y1) using a $colour. If optional argument $fill is true then the diamond is filled. For example</p>

<pre>           ***        
       ****   ****
    ***           ***
       ****   ****
           ***
</pre> <h3><b>new()</b></h3>
<p>Virtual - must be overridden.</p>
<p>Recommend that it at least supports &quot;-file&quot; (filename), &quot;-width&quot; and &quot;-height&quot;.</p> <h3><b>new_from_serialised()</b></h3>
<p>Not implemented. Recommended for inheritors. Should accept a string serialised using <b>serialise()</b> and return an object (reference).</p> <h3><b>serialise()</b></h3>
<p>Not implemented. Recommended for inheritors. Should return a string representation (ideally compressed).</p> <h3><b>get()</b></h3>
<pre>    my $width = $i-&gt;get( -width ) ;
    my( $hotx, $hoty ) = $i-&gt;get( -hotx, -hoty ) ;
</pre>
<p>Get any of the object's attributes. Multiple attributes may be requested in a single call.</p>
<p>See &quot;xy&quot; get/set colours of the image itself.</p> <h3><b>set()</b></h3>
<p>Virtual - must be overridden.</p>
<p>Set any of the object's attributes. Multiple attributes may be set in a single call; some attributes are read-only.</p>
<p>See &quot;xy&quot; get/set colours of the image itself.</p> <h3><b>xy()</b></h3>
<p>Virtual - must be overridden. Expected to provide the following functionality:</p>

<pre>    $i-&gt;xy( 4, 11, '#123454' ) ;    # Set the colour at point 4,11
    my $colour = $i-&gt;xy( 9, 17 ) ;  # Get the colour at point 9,17
</pre>
<p>Get/set colours using x, y coordinates; coordinates start at 0.</p>
<p>When called to set the colour the value returned is class specific; when called to get the colour the value returned is the colour name, e.g. 'blue' or '#f0f0f0', etc, e.g.</p>

<pre>    $colour = xy( $x, $y ) ;  # e.g. #123456 
    xy( $x, $y, $colour ) ;   # Return value is class specific
</pre>
<p>We don't normally pick up the return value when setting the colour.</p> <h3><b>load()</b></h3>
<p>Virtual - must be overridden. Expected to provide the following functionality:</p>

<pre>    $i-&gt;load ;
    $i-&gt;load( 'test.xpm' ) ;
</pre>
<p>Load the image from the &quot;-file&quot; attribute filename. Or if a filename parameter is given then set &quot;-file&quot; to that name and load it.</p> <h3><b>save()</b></h3>
<p>Virtual - must be overridden. Expected to provide the following functionality:</p>

<pre>    $i-&gt;save ;
    $i-&gt;save( 'test.xpm' ) ;
</pre>
<p>Save the image to the &quot;-file&quot; attribute filename. Or if a filename parameter is given then set &quot;-file&quot; to that name and save to there.</p>
<p>The save format depends on the &quot;Image::Base&quot; subclass. Some implement a &quot;-file_format&quot; attribute if multiple formats can be saved.</p> <h3><b>add_colours()</b></h3>
<p>Add colours to the image palette, if applicable.</p>

<pre>    $i-&gt;add_colours( $name, $name, ...)
</pre>
<p>The drawing functions add colours as necessary, so this is just a way to pre-load the palette.</p>
<p>add_colours() does nothing for images which don't have a palette or can't take advantage of pre-loading colour names. The base code in &quot;Image::Base&quot; is a no-op.</p> <h2>ATTRIBUTES</h2>
<p>The attributes for new(), get() and set() are up to the subclasses, but the common settings, when available, include</p>
<dl> 
<dt>&quot;-width&quot; (integers)</dt> 
 
<dt>&quot;-height&quot;</dt> 
<dd>The size of the image. These might be create-only with new() taking a size which is then fixed. If the image can be resized then set() of &quot;-width&quot; and/or &quot;-height&quot; does a resize.</dd> 
<dt>&quot;-file&quot; (string)</dt> 
<dd>Set by new() reading a file, or load() or save() if passed a filename, or just by set() ready for a future load() or save().</dd> 
<dt>&quot;-file_format&quot; (string)</dt> 
<dd>The name of the file format loaded or to save as. This is generally an abbreviation like &quot;XPM&quot;, set by load() or set() and then used by save().</dd> 
<dt>&quot;-hotx&quot; (integers, or maybe -1 or maybe &quot;undef&quot;)</dt> 
 
<dt>&quot;-hoty&quot;</dt> 
<dd>The coordinates of the &quot;hotspot&quot; position. Images which can be a mouse cursor or similar have a position within the image which is the active pixel for clicking etc. For example XPM and CUR (cursor form of ICO) formats have hotspot positions.</dd> 
<dt>&quot;-zlib_compression&quot; (integer -1 to 9, or &quot;undef&quot;)</dt> 
<dd>The compression level for images which use Zlib, such as PNG. 0 is no compression, 9 is maximum compression. -1 is the Zlib compiled-in default (usually 6). &quot;undef&quot; means no setting to use an image library default if it has one, or the Zlib default. <p>For reference, PNG format doesn't record the compression level used in the file, so for it &quot;-zlib_compression&quot; can be set() to control a save(), but generally won't read back from a load().</p> </dd> 
<dt>&quot;-quality_percent&quot; (integer 0 to 100, or &quot;undef&quot;)</dt> 
<dd>The quality level for saving lossy image formats such as JPEG. 0 is the worst quality, 100 is the best. Lower quality should mean a smaller file, but fuzzier. &quot;undef&quot; means no setting which gives some image library default.</dd>
</dl> <h2>ALGORITHMS</h2> <h3>Lines</h3>
<p>Sloping lines are drawn by a basic Bressenham line drawing algorithm with integer-only calculations. It ends up drawing the same set of pixels no matter which way around the two endpoints are passed.</p>
<p>Would there be merit in rounding odd numbers of pixels according to which way around line ends are given? Eg. a line 0,0 to 4,1 might do 2 pixels on y=0 and 3 on y=1, but 4,1 to 0,0 the other way around. Or better to have consistency either way around? For reference, in the X11 drawing model the order of the ends doesn't matter for &quot;wide&quot; lines, but for implementation-dependent &quot;thin&quot; lines it's only encouraged, not required.</p> <h3>Ellipses</h3>
<p>Ellipses are drawn with the midpoint ellipse algorithm. This algorithm chooses between points x,y or x,y-1 according to whether the position x,y-0.5 is inside or outside the ellipse (and similarly x+0.5,y on the vertical parts).</p>
<p>The current ellipse code ends up with 0.5's in the values, which means floating point, but is still exact since binary fractions like 0.5 are exactly representable. Some rearrangement and factors of 2 could make it all-integer. The &quot;discriminator&quot; in the calculation may exceed 53-bits of float mantissa at around 160,000 pixels wide or high. That might affect the accuracy of the pixels chosen, but should be no worse than that.</p> <h3>Diamond</h3>
<p>The current code draws a diamond with the Bressenham line algorithm along each side. Just one line is calculated and is then replicated to the four sides, which ensures the result is symmetric. Rounding in the line (when width not a multiple or height, or vice versa) is biased towards making the pointier vertices narrower. That tends to look better, especially when the diamond is small.</p> <h3>Image Libraries</h3>
<p>The subclasses like GD or PNGwriter which are front-ends to other drawing libraries don't necessarily use these base algorithms, but can be expected to something sensible within the given line endpoints or ellipse bounding box. (Among the image libraries it's surprising how variable the quality of the ellipse drawing is.)</p> <h2>SEE ALSO</h2>
<p>Image::Xpm, Image::Xbm, Image::Pbm, Image::Base::GD, Image::Base::Imager, Image::Base::Imlib2, Image::Base::Magick, Image::Base::PNGwriter, Image::Base::SVG, Image::Base::SVGout, Image::Base::Text, Image::Base::Multiplex</p>
<p>Image::Base::Gtk2::Gdk::Drawable, Image::Base::Gtk2::Gdk::Image, Image::Base::Gtk2::Gdk::Pixbuf, Image::Base::Gtk2::Gdk::Pixmap, Image::Base::Gtk2::Gdk::Window</p>
<p>Image::Base::Prima::Drawable, Image::Base::Prima::Image</p>
<p>Image::Base::Tk::Canvas, Image::Base::Tk::Photo</p>
<p>Image::Base::Wx::Bitmap, Image::Base::Wx::DC, Image::Base::Wx::Image</p>
<p>Image::Base::X11::Protocol::Drawable, Image::Base::X11::Protocol::Pixmap, Image::Base::X11::Protocol::Window</p>
<p>&quot;http://user42.tuxfamily.org/image-base/index.html&quot;</p> <h2>AUTHOR</h2>
<p>Mark Summerfield. I can be contacted as &lt;summer@perlpress.com&gt; - please include the word 'imagebase' in the subject line.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) Mark Summerfield 2000. All Rights Reserved.</p>
<p>Copyright (c) Kevin Ryde 2010, 2011, 2012.</p>
<p>This module may be used/distributed/modified under the LGPL.</p>
