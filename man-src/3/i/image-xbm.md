---
title: "Image::Xbm(3)"
name: "image-xbm"
section: "3"
letter: "i"
url: "/docs/linux/man/3-image-xbm/"
description: "Image::Xbm – Load, create, manipulate and save xbm image files."
---

<p>Image::Xbm – Load, create, manipulate and save xbm image files.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Image::Xbm ;
    my $j = Image::Xbm-&gt;new( -file, 'balArrow.xbm' ) ;
    my $i = Image::Xbm-&gt;new( -width =&gt; 10, -height =&gt; 16 ) ;
    my $h = $i-&gt;new ; # Copy of $i
    my $p = Image::Xbm-&gt;new_from_string( "###\n#-#\n###" ) ;
    my $q = $p-&gt;new_from_string( "H##", "#-#", "###" ) ;
    my $s = $q-&gt;serialse ; # Compresses a little too.
    my $t = Image::Xbm-&gt;new_from_serialsed( $s ) ;
    $i-&gt;xybit( 5, 8, 1 ) ;           # Set a bit
    print '1' if $i-&gt;xybit( 9, 3 ) ; # Get a bit
    print $i-&gt;xy( 4, 5 ) ;           # Will print black or white
    $i-&gt;vec( 24, 0 ) ;            # Set a bit using a vector offset
    print '1' if $i-&gt;vec( 24 ) ;  # Get a bit using a vector offset
    print $i-&gt;get( -width ) ;     # Get and set object and class attributes
    $i-&gt;set( -height, 15 ) ;
    $i-&gt;load( 'test.xbm' ) ;
    $i-&gt;save ;
    print "equal\n" if $i-&gt;is_equal( $j ) ; 
    print $j-&gt;as_string ;
    #####-
    ###---
    ###---
    #--#--
    #---#-
    -----#
    print $j-&gt;as_binstring ;
    1111101110001110001001001000100000010000</code></pre><p>View an xbm file from the command line:</p><pre><code>    % perl -MImage::Xbm -e'print Image::Xbm-&gt;new(-file,shift)-&gt;as_string' file</code></pre><p>Create an xbm file from the command line:</p><pre><code>    % perl -MImage::Xbm -e'Image::Xbm-&gt;new_from_string("###\n#-#\n-#-")-&gt;save("test.xbm")'</code></pre><h2>DESCRIPTION</h2>
<p>This class module provides basic load, manipulate and save functionality for the xbm file format. It inherits from &quot;Image::Base&quot; which provides additional manipulation functionality, e.g. new_from_image(). See the &quot;Image::Base&quot; pod for information on adding your own functionality to all the &quot;Image::Base&quot; derived classes.</p> <h3><b>new()</b></h3>
<pre>    my $i = Image::Xbm-&gt;new( -file =&gt; 'test.xbm' ) ;
    my $j = Image::Xbm-&gt;new( -width =&gt; 12, -height =&gt; 18 ) ;
    my $k = $i-&gt;new ;
</pre>
<p>We can create a new xbm image by reading in a file, or by creating an image from scratch (all the bits are unset by default), or by copying an image object that we created earlier.</p>
<p>If we set &quot;-file&quot; then all the other arguments are ignored (since they're taken from the file). If we don't specify a file, &quot;-width&quot; and &quot;-height&quot; are mandatory.</p>
<dl> 
<dt>&quot;-file&quot;</dt> 
<dd>The name of the file to read when creating the image. May contain a full path. This is also the default name used for &quot;load&quot;ing and &quot;save&quot;ing, though it can be overridden when you load or save.</dd> 
<dt>&quot;-width&quot;</dt> 
<dd>The width of the image; taken from the file or set when the object is created; read-only.</dd> 
<dt>&quot;-height&quot;</dt> 
<dd>The height of the image; taken from the file or set when the object is created; read-only.</dd> 
<dt>&quot;-hotx&quot;</dt> 
<dd>The x-coord of the image's hotspot; taken from the file or set when the object is created. Set to -1 if there is no hotspot.</dd> 
<dt>&quot;-hoty&quot;</dt> 
<dd>The y-coord of the image's hotspot; taken from the file or set when the object is created. Set to -1 if there is no hotspot.</dd> 
<dt>&quot;-bits&quot;</dt> 
<dd>The bit vector that stores the image; read-only.</dd>
</dl> <h3><b>new_from_string()</b></h3>
<pre>    my $p = Image::Xbm-&gt;new_from_string( &quot;###\n#-#\n###&quot; ) ;
    my $q = $p-&gt;new_from_string( &quot;H##&quot;, &quot;#-#&quot;, &quot;###&quot; ) ;
    my $r = $p-&gt;new_from_string( $p-&gt;as_string ) ;
</pre>
<p>Create a new bitmap from a string or from an array or list of strings. If you want to use different characters you can:</p>

<pre>    Image::Xbm-&gt;set( -setch =&gt; 'X', -unsetch =&gt; ' ' ) ;
    my $s = $p-&gt;new_from_string( &quot;XXX&quot;, &quot;X X&quot;, &quot;XhX&quot; ) ;
</pre>
<p>You can also specify a hotspot by making one of the characters a 'H' (set bit hotspot) or 'h' (unset bit hotspot) -- you can use different characters by setting &quot;-sethotch&quot; and &quot;-unsethotch&quot; respectively.</p> <h3><b>new_from_serialised()</b></h3>
<pre>    my $i = Image::Xbm-&gt;new_from_serialised( $s ) ;
</pre>
<p>Creates an image from a string created with the serialse() method. Since such strings are a little more compressed than xbm files or Image::Xbm objects they might be useful if storing a lot of bitmaps, or for transferring bitmaps over comms links.</p> <h3><b>serialise()</b></h3>
<pre>    my $s = $i-&gt;serialise ;
</pre>
<p>Creates a string version of the image which can be completed recreated using the &quot;new_from_serialised&quot; method.</p> <h3><b>get()</b></h3>
<pre>    my $width = $i-&gt;get( -width ) ;
    my( $hotx, $hoty ) = $i-&gt;get( -hotx, -hoty ) ;
</pre>
<p>Get any of the object's attributes. Multiple attributes may be requested in a single call.</p>
<p>See &quot;xy&quot; and &quot;vec&quot; to get/set bits of the image itself.</p> <h3><b>set()</b></h3>
<pre>    $i-&gt;set( -hotx =&gt; 120, -hoty =&gt; 32 ) ;
</pre>
<p>Set any of the object's attributes. Multiple attributes may be set in a single call. Except for &quot;-setch&quot; and &quot;-unsetch&quot; all attributes are object attributes; some attributes are read-only.</p>
<p>See &quot;xy&quot; and &quot;vec&quot; to get/set bits of the image itself.</p> <h3>class attributes</h3>
<pre>    Image::Xbm-&gt;set( -setch =&gt; 'X' ) ;
    $i-&gt;set( -setch =&gt; '@', -unsetch =&gt; '*' ) ;
</pre>
<dl> 
<dt>&quot;-setch&quot;</dt> 
<dd>The character to print set bits as when using &quot;as_string&quot;, default is '#'. This is a class attribute accessible from the class or an object via &quot;get&quot; and &quot;set&quot;.</dd> 
<dt>&quot;-unsetch&quot;</dt> 
<dd>The character to print set bits as when using &quot;as_string&quot;, default is '-'. This is a class attribute accessible from the class or an object via &quot;get&quot; and &quot;set&quot;.</dd> 
<dt>&quot;-sethotch&quot;</dt> 
<dd>The character to print set bits as when using &quot;as_string&quot;, default is 'H'. This is a class attribute accessible from the class or an object via &quot;get&quot; and &quot;set&quot;.</dd> 
<dt>&quot;-unsethotch&quot;</dt> 
<dd>The character to print set bits as when using &quot;as_string&quot;, default is 'h'. This is a class attribute accessible from the class or an object via &quot;get&quot; and &quot;set&quot;.</dd>
</dl> <h3><b>xybit()</b></h3>
<pre>    $i-&gt;xy( 4, 11, 1 ) ;      # Set the bit at point 4,11
    my $v = $i-&gt;xy( 9, 17 ) ; # Get the bit at point 9,17
</pre>
<p>Get/set bits using x, y coordinates; coordinates start at 0.</p> <h3><b>xy()</b></h3>
<pre>    $i-&gt;xy( 4, 11, 'black' ) ;  # Set the bit from a colour at point 4,11
    my $v = $i-&gt;xy( 9, 17 ) ;   # Get the bit as a colour at point 9,17
</pre>
<p>Get/set bits using colours using x, y coordinates; coordinates start at 0.</p>
<p>If set with a colour of 'black' or a numeric value &gt; 0 or a string not matching /^#0+$/ then the bit will be set, otherwise it will be cleared.</p>
<p>If you get a colour you will always get 'black' or 'white'.</p> <h3><b>vec()</b></h3>
<pre>    $i-&gt;vec( 43, 0 ) ;      # Unset the bit at offset 43
    my $v = $i-&gt;vec( 87 ) ; # Get the bit at offset 87
</pre>
<p>Get/set bits using vector offsets; offsets start at 0.</p> <h3><b>load()</b></h3>
<pre>    $i-&gt;load ;
    $i-&gt;load( 'test.xbm' ) ;
</pre>
<p>Load the image whose name is given, or if none is given load the image whose name is in the &quot;-file&quot; attribute.</p> <h3><b>save()</b></h3>
<pre>    $i-&gt;save ;
    $i-&gt;save( 'test.xbm' ) ;
</pre>
<p>Save the image using the name given, or if none is given save the image using the name in the &quot;-file&quot; attribute. The image is saved in xbm format, e.g.</p>

<pre>    #define test_width 6
    #define test_height 6
    static unsigned char test_bits[] = {
     0x1f, 0x07, 0x07, 0x09, 0x11, 0x20 } ;
</pre> <h3><b>is_equal()</b></h3>
<pre>    print &quot;equal\n&quot; if $i-&gt;is_equal( $j ) ;
</pre>
<p>Returns true (1) if the images are equal, false (0) otherwise. Note that hotspots and filenames are ignored, so we compare width, height and the actual bits only.</p> <h3><b>as_string()</b></h3>
<pre>    print $i-&gt;as_string ;
</pre>
<p>Returns the image as a string, e.g.</p>

<pre>    #####-
    ###---
    ###---
    #--#--
    #---#-
    -----#
</pre>
<p>The characters used may be changed by &quot;set&quot;ting the &quot;-setch&quot; and &quot;-unsetch&quot; characters. If you give &quot;as_string&quot; a parameter it will print out the hotspot if present using &quot;-sethotch&quot; or &quot;-unsethotch&quot; as appropriate, e.g.</p>

<pre>    print $n-&gt;as_string( 1 ) ;
    H##
    #-#
    ###
</pre> <h3><b>as_binstring()</b></h3>
<pre>    print $i-&gt;as_binstring ;
</pre>
<p>Returns the image as a string of 0's and 1's, e.g.</p>

<pre>    1111101110001110001001001000100000010000
</pre> <h2>CHANGES</h2>
<p>2024/11/10</p>
<p>Allow filehandles in <b>new()</b></p>
<p>2016/02/23 (Slaven Rezic)</p>
<p>Make sure macro/variable names are always sane.</p>
<p>More strict parsing of bits.</p>
<p>2000/11/09</p>
<p>Added Jerrad Pierce's patch to allow <b>load()</b> to accept filehandles or strings; will document in next release.</p>
<p>2000/05/05</p>
<p>Added <b>new_from_serialised()</b> and <b>serialise()</b> methods.</p>
<p>2000/05/04</p>
<p>Made <b>xy()</b> compatible with Image::Base, use <b>xybit()</b> for the earlier functionality.</p>
<p>2000/05/01</p>
<p>Improved speed of <b>vec()</b>, <b>xy()</b> and <b>as_string()</b>.</p>
<p>Tried use integer to improve speed but according to Benchmark it made the code slower so I dropped it; interestingly perl 5.6.0 was around 25% slower than perl 5.004 with and without use integer.</p>
<p>2000/04/30</p>
<p>Created.</p> <h2>AUTHOR</h2>
<p>Mark Summerfield. I can be contacted as &lt;summer@perlpress.com&gt; - please include the word 'xbm' in the subject line.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) Mark Summerfield 2000. All Rights Reserved.</p>
<p>This module may be used/distributed/modified under the LGPL.</p>
