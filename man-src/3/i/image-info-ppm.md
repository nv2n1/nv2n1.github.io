---
title: "Image::Info::PPM(3)"
name: "image-info-ppm"
section: "3"
letter: "i"
url: "/docs/linux/man/3-image-info-ppm/"
description: "Image::Info::PPM – PPM support Image::Info"
---

<p>Image::Info::PPM – PPM support Image::Info</p> <h2>SYNOPSIS</h2>
<pre><code> use Image::Info qw(image_info dim);
 my $info = image_info("image.ppm");
 if (my $error = $info-&gt;{error}) {
     die "Can't parse image info: $error\n";
 }
 my($w, $h) = dim($info);</code></pre><h2>DESCRIPTION</h2>
<p>This modules adds ppm support to Image::Info.</p>
<p>It is loaded and used automatically.</p> <h2>METHODS</h2> <h3><b>process_file()</b></h3>
<pre>        $info-&gt;process_file($source, $options);
</pre>
<p>Processes one file and sets the found info fields in the $info object.</p> <h2>AUTHOR</h2>
<p>Gisle Aas.</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
