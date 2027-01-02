---
title: "Image::Info::XBM(3)"
name: "image-info-xbm"
section: "3"
letter: "i"
url: "/docs/linux/man/3-image-info-xbm/"
description: "Image::Info::XBM – XBM support for Image::Info"
---

<p>Image::Info::XBM – XBM support for Image::Info</p> <h2>SYNOPSIS</h2>
<pre><code> use Image::Info qw(image_info dim);
 my $info = image_info("image.xbm");
 if (my $error = $info-&gt;{error}) {
     die "Can't parse image info: $error\n";
 }
 my $color = $info-&gt;{color_type};
 my($w, $h) = dim($info);</code></pre><h2>DESCRIPTION</h2>
<p>This modules supplies the standard key names except for Compression, Gamma, Interlace, LastModificationTime, as well as:</p>
<dl> 
<dt>HotSpotX</dt> 
<dd>The x-coord of the image's hotspot. Set to -1 if there is no hotspot.</dd> 
<dt>HotSpotY</dt> 
<dd>The y-coord of the image's hotspot. Set to -1 if there is no hotspot.</dd> 
<dt>L1D_Histogram</dt> 
<dd>Reference to an array representing a one dimensional luminance histogram. This key is only present if &quot;image_info&quot; is invoked as &quot;image_info($file, L1D_Histogram=&gt;1)&quot;. The range is from 0 to 1.</dd>
</dl> <h2>METHODS</h2> <h3><b>process_file()</b></h3>
<pre>        $info-&gt;process_file($source, $options);
</pre>
<p>Processes one file and sets the found info fields in the $info object.</p>  <h2>FILES</h2>
<p>This module requires Image::Xbm</p> <h2>SEE ALSO</h2>
<p>Image::Info, Image::Xbm</p> <h2>NOTES</h2>
<p>For more information about XBM see &lt;http://www.martinreddy.net/gfx/2d/XBM.txt&gt;.</p> <h2>AUTHOR</h2>
<p>Jerrad Pierce &lt;belg4mit@mit.edu&gt;/&lt;webmaster@pthbb.org&gt;</p>
<p>Tels - (c) 2006</p>
<p>Current maintainer: Slaven Rezic &lt;srezic@cpan.org&gt;</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
