---
title: "Image::Info::GIF(3)"
name: "image-info-gif"
section: "3"
letter: "i"
url: "/docs/linux/man/3-image-info-gif/"
description: "Image::Info::GIF – Graphics Interchange Format support for Image::Info"
---

<p>Image::Info::GIF – Graphics Interchange Format support for Image::Info</p> <h2>SYNOPSIS</h2>
<pre><code> use Image::Info qw(image_info dim);
 my $info = image_info("image.gif");
 if (my $error = $info-&gt;{error}) {
     die "Can't parse image info: $error\n";
 }
 my $color = $info-&gt;{color_type};
 my($w, $h) = dim($info);</code></pre><h2>DESCRIPTION</h2>
<p>This module supplies the standard key names as well as</p>
<dl> 
<dt>GIF_Loop</dt> 
<dd>The Netscape-2.0 extension to loop animation sequences is represented by the GIF_Loop key for the first image. The value is either &quot;forever&quot; or a number indicating loop count.</dd>
</dl>
<p>head1 METHODS</p> <h3><b>process_file()</b></h3>
<pre>        $info-&gt;process_file($source, $options);
</pre>
<p>Processes one file and sets the found info fields in the $info object.</p> <h2>SEE ALSO</h2>
<p>Image::Info</p>
