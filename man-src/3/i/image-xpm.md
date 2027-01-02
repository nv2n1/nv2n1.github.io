---
title: "Image::Xpm(3)"
name: "image-xpm"
section: "3"
letter: "i"
url: "/docs/linux/man/3-image-xpm/"
description: "Image::Xpm – Load, create, manipulate and save xpm image files."
---

<p>Image::Xpm – Load, create, manipulate and save xpm image files.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Image::Xpm;
    my $j = Image::Xpm-&gt;new(-file, 'Camel.xpm');
    my $i = Image::Xpm-&gt;new(-width =&gt; 10, -height =&gt; 16);
    my $h = $i-&gt;new; # Copy of $i
    $i-&gt;xy(5, 8, 'red');       # Set a colour (&amp; add to palette if necessary)
    print $i-&gt;xy(9, 3);        # Get a colour
    $i-&gt;xy(120, 130, '#1256DD');
    $i-&gt;xy(120, 130, $i-&gt;rgb2colour(66, 0x4D, 31));
    $i-&gt;vec(24, '#808080');    # Set a colour using a vector offset
    print $i-&gt;vec(24);         # Get a colour using a vector offset
    print $i-&gt;get(-width);     # Get and set object attributes
    $i-&gt;set(-height, 15);
    $i-&gt;load('test.xpm');
    $i-&gt;save;
    # Changing just the palette
    $i-&gt;add_colours(qw(red green blue #123456 #C0C0C0));
    $i-&gt;del_colour('blue');</code></pre><h2>DESCRIPTION</h2>
<p>This class module provides basic load, manipulate and save functionality for the xpm file format. It inherits from &quot;Image::Base&quot; which provides additional manipulation functionality, e.g. new_from_image(). See the &quot;Image::Base&quot; pod for information on adding your own functionality to all the Image::Base derived classes.</p> <h3><b>new()</b></h3>
<pre>    my $i = Image::Xpm-&gt;new(-file =&gt; 'test.xpm');
    my $j = Image::Xpm-&gt;new(-width =&gt; 12, -height =&gt; 18);
    my $k = $i-&gt;new;
</pre>
<p>We can create a new xpm image by reading in a file, or by creating an image from scratch (all the pixels are white by default), or by copying an image object that we created earlier.</p>
<p>If we set &quot;-file&quot; then all the other arguments are ignored (since they're taken from the file). If we don't specify a file, &quot;-width&quot; and &quot;-height&quot; are mandatory and &quot;-cpp&quot; will default to 1 unless specified otherwise.</p>
<dl> 
<dt>&quot;-file&quot;</dt> 
<dd>The name of the file to read when creating the image. May contain a full path. This is also the default name used for &quot;load&quot;ing and &quot;save&quot;ing, though it can be overridden when you load or save.</dd> 
<dt>&quot;-width&quot;</dt> 
<dd>The width of the image; taken from the file or set when the object is created; read-only.</dd> 
<dt>&quot;-height&quot;</dt> 
<dd>The height of the image; taken from the file or set when the object is created; read-only.</dd> 
<dt>&quot;-cpp&quot;</dt> 
<dd>Characters per pixel. Commonly 1 or 2, default is 1 for images created by the module; read-only. <p>See the example for how to change an image's cpp.</p> </dd> 
<dt>&quot;-hotx&quot;</dt> 
<dd>The x-coord of the image's hotspot; taken from the file or set when the object is created. Set to -1 if there is no hotspot.</dd> 
<dt>&quot;-hoty&quot;</dt> 
<dd>The y-coord of the image's hotspot; taken from the file or set when the object is created. Set to -1 if there is no hotspot.</dd> 
<dt>&quot;-ncolours&quot;</dt> 
<dd>The number of unique colours in the palette. The image may not be using all of them; read-only.</dd> 
<dt>&quot;-cindex&quot;</dt> 
<dd>An hash whose keys are colour names, e.g. '#123456' or 'blue' and whose values are the palette names, e.g. ' ', '#', etc; read-only. If you want to add more colours to the image itself simply write pixels with the new colours using &quot;xy&quot;; if you want to add more colours to the palette without necessarily using them in the image use &quot;add_colours&quot;.</dd> 
<dt>&quot;-palette&quot;</dt> 
<dd>A hash whose keys are the palette names, e.g. ' ', '#', etc. and whose values are hashes of colour type x colour name pairs, e.g. &quot;c =&gt; red&quot;, etc; read-only. If you want to add more colours to the image itself simply write pixels with the new colours using &quot;xy&quot;; if you want to add more colours to the palette without necessarily using them in the image use &quot;add_colours&quot;.</dd> 
<dt>&quot;-pixels&quot;</dt> 
<dd>A string of palette names which constitutes the data for the image itself; read-only.</dd> 
<dt>&quot;-extname&quot;</dt> 
<dd>The name of the extension text if any; commonly XPMEXT; read-only.</dd> 
<dt>&quot;-extlines&quot;</dt> 
<dd>The lines of text of any extensions; read-only.</dd> 
<dt>&quot;-comments&quot;</dt> 
<dd>An array (possibly empty) of comment lines that were in a file that was read in; they will be written out although we make no guarantee regarding their placement; read-only.</dd>
</dl> <h3><b>get()</b></h3>
<pre>    my $width = $i-&gt;get(-width);
    my ($hotx, $hoty) = $i-&gt;get(-hotx, -hoty);
</pre>
<p>Get any of the object's attributes. Multiple attributes may be requested in a single call.</p>
<p>See &quot;xy&quot; and &quot;vec&quot; to get/set colours of the image itself.</p> <h3><b>set()</b></h3>
<pre>    $i-&gt;set(-hotx =&gt; 120, -hoty =&gt; 32);
</pre>
<p>Set any of the object's attributes. Multiple attributes may be set in a single call; some attributes are read-only.</p>
<p>See &quot;xy&quot; and &quot;vec&quot; to get/set colours of the image itself.</p> <h3><b>xy()</b></h3>
<pre>    $i-&gt;xy(4, 11, '#123454');    # Set the colour at point 4,11
    my $v = $i-&gt;xy(9, 17);       # Get the colour at point 9,17
</pre>
<p>Get/set colours using x, y coordinates; coordinates start at 0. If the colour does not exist in the palette it will be added automatically.</p>
<p>When called to set the colour the value returned is characters used for that colour in the palette; when called to get the colour the value returned is the colour name, e.g. 'blue' or '#f0f0f0', etc, e.g.</p>

<pre>    $colour = xy($x, $y);            # e.g. #123456 
    $cc     = xy($x, $y, $colour);   # e.g. !
</pre>
<p>We don't normally pick up the return value when setting the colour.</p> <h3><b>vec()</b></h3>
<pre>    $i-&gt;vec(43, 0);      # Unset the bit at offset 43
    my $v = $i-&gt;vec(87); # Get the bit at offset 87
</pre>
<p>Get/set bits using vector offsets; offsets start at 0. The offset of a pixel is ((y * width * cpp) + (x * cpp)).</p>
<p>The sort of return value depends on whether we are reading (getting) or writing (setting) the colour - see &quot;xy&quot; for an explanation.</p> <h3><b>rgb2colour()</b> and <b>rgb2color()</b></h3>
<pre>    $i-&gt;rgb2colour(0xff, 0x40, 0x80);    # Returns #ff4080
    Image::Xpm-&gt;rgb2colour(10, 20, 30);  # Returns #0a141e
</pre>
<p>Convenience class or object methods which accept three integers and return a colour name string.</p> <h3><b>load()</b></h3>
<pre>    $i-&gt;load;
    $i-&gt;load('test.xpm');
</pre>
<p>Load the image whose name is given, or if none is given load the image whose name is in the &quot;-file&quot; attribute.</p> <h3><b>save()</b></h3>
<pre>    $i-&gt;save;
    $i-&gt;save('test.xpm');
</pre>
<p>Save the image using the name given, or if none is given save the image using the name in the &quot;-file&quot; attribute. The image is saved in xpm format.</p> <h3><b>add_colours()</b> and <b>add_colors()</b></h3>
<pre>    $i-&gt;add_colours(qw(#C0C0DD red blue #123456));
</pre>
<p>These are for adding colours to the palette; you don't need to use them to set a pixel's colour - use &quot;xy&quot; for that.</p>
<p>Add one or more colour names either as hex strings or as literal colour names. These are always added as type 'c' colours; duplicates are ignored.</p>
<p>NB If you just want to set some pixels in colours that may not be in the palette, simply do so using &quot;xy&quot; since new colours are added automatically.</p> <h3><b>del_colour()</b> and <b>del_color()</b></h3>
<pre>    $i-&gt;del_colour('green');
</pre>
<p>Delete a colour from the palette; returns undef if the colour isn't in the palette, false (0) if the colour is in the palette but also in the image, or true (1) if the colour has been deleted (i.e. it was in the palette but not in use in the image).</p> <h2>EXAMPLE</h2> <h3>Changing the -cpp of an image:</h3>
<pre>    my $i = Image::Xpm(-file =&gt; 'test1.xpm'); # test1.xpm has cpp == 1
    my $j = $i-&gt;new_from_image('Image::xpm', -cpp =&gt; 2);
    $j-&gt;save('test2.xpm');
    # Could have written 2nd line above as:
    my $j = $i-&gt;new_from_image(ref $i, -cpp =&gt; 2);
</pre> <h2>AUTHOR</h2>
<p>Mark Summerfield. I can be contacted as &lt;summer@perlpress.com&gt; - please include the word 'xpm' in the subject line.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) Mark Summerfield 2000. All Rights Reserved.</p>
<p>This module may be used/distributed/modified under the GPL.</p>
