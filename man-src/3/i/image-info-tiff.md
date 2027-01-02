---
title: "Image::Info::TIFF(3)"
name: "image-info-tiff"
section: "3"
letter: "i"
url: "/docs/linux/man/3-image-info-tiff/"
description: "Image::Info::TIFF – TIFF support for Image::Info"
---

<p>Image::Info::TIFF – TIFF support for Image::Info</p> <h2>SYNOPSIS</h2>
<pre><code> use Image::Info qw(image_info dim);
 my $info = image_info("image.tif");
 if (my $error = $info-&gt;{error}) {
     die "Can't parse image info: $error\n";
 }
 print $info-&gt;{BitPerSample};
 my($w, $h) = dim($info);</code></pre><h2>DESCRIPTION</h2>
<p>This module adds TIFF support for Image::Info.</p> <h2>METHODS</h2> <h3><b>process_file()</b></h3>
<pre>        $info-&gt;process_file($source, $options);
</pre>
<p>Processes one file and sets the found info fields in the $info object.</p> <h2>SEE ALSO</h2>
<p>Image::Info</p> <h2>AUTHOR</h2>
<p>Jerrad Pierce &lt;belg4mit@mit.edu&gt;/&lt;webmaster@pthbb.org&gt;</p>
<p>Patches and fixes by Ben Wheeler.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
