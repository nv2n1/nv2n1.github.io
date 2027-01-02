---
title: "Image::Info::XPM(3)"
name: "image-info-xpm"
section: "3"
letter: "i"
url: "/docs/linux/man/3-image-info-xpm/"
description: "Image::Info::XPM – XPM support for Image::Info"
---

<p>Image::Info::XPM – XPM support for Image::Info</p> <h2>SYNOPSIS</h2>
<pre><code> use Image::Info qw(image_info dim);
 my $info = image_info("image.xpm");
 if (my $error = $info-&gt;{error}) {
     die "Can't parse image info: $error\n";
 }
 my $color = $info-&gt;{color_type};
 my($w, $h) = dim($info);</code></pre><h2>DESCRIPTION</h2>
<p>This modules supplies the standard key names except for Compression, Gamma, Interlace, LastModificationTime, as well as:</p>
<dl> 
<dt>ColorPalette</dt> 
<dd>Reference to an array of all colors used. This key is only present if &quot;image_info&quot; is invoked as &quot;image_info($file, ColorPalette&gt;=1)&quot;.</dd> 
<dt>ColorTableSize</dt> 
<dd>The number of colors the image uses.</dd> 
<dt>HotSpotX</dt> 
<dd>The x-coord of the image's hotspot. Set to -1 if there is no hotspot.</dd> 
<dt>HotSpotY</dt> 
<dd>The y-coord of the image's hotspot. Set to -1 if there is no hotspot.</dd> 
<dt>L1D_Histogram</dt> 
<dd>Reference to an array representing a one dimensional luminance histogram. This key is only present if &quot;image_info&quot; is invoked as &quot;image_info($file, L1D_Histogram=&gt;1)&quot;. The range is from 0 to 255, however auto-vivification is used so a null field is also 0, and the array may not actually contain 255 fields.</dd> 
<dt>XPM_CharactersPerPixel</dt> 
<dd>This is typically 1 or 2. See Image::Xpm.</dd> 
<dt>XPM_Extension-.*</dt> 
<dd>XPM Extensions (the most common is XPMEXT) if present.</dd>
</dl> <h2>METHODS</h2> <h3><b>process_file()</b></h3>
<pre>        $info-&gt;process_file($source, $options);
</pre>
<p>Processes one file and sets the found info fields in the $info object.</p> <h2>FILES</h2>
<p>This module requires Image::Xpm</p>
<p><i>$Image::Info::XPM::RGBLIB</i><i></i> is set to <i>/usr/X11R6/lib/X11/rgb.txt</i> or an equivalent path (see the &quot;_get_rgb_txt&quot; function for the complete list) by default, this is used to resolve textual color names to their RGB counterparts.</p> <h2>SEE ALSO</h2>
<p>Image::Info, Image::Xpm</p> <h2>NOTES</h2>
<p>For more information about XPM see &lt;ftp://ftp.x.org/contrib/libraries/xpm-README.html&gt;</p> <h2>CAVEATS</h2>
<p>While the module attempts to be as robust as possible, it may not recognize older XPMs (Versions 1-3), if this is the case try inserting /* XPM */ as the first line.</p> <h2>AUTHOR</h2>
<p>Jerrad Pierce &lt;belg4mit@mit.edu&gt;/&lt;webmaster@pthbb.org&gt;</p>
<p>Tels - (c) 2006.</p>
<p>Now maintained by Slaven Rezic &lt;srezic@cpan.org&gt;.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
