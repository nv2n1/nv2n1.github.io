---
title: "Image::Info::AVIF(3)"
name: "image-info-avif"
section: "3"
letter: "i"
url: "/docs/linux/man/3-image-info-avif/"
description: "Image::Info::AVIF – AV1 Image File Format support for Image::Info"
---

<p>Image::Info::AVIF – AV1 Image File Format support for Image::Info</p> <h2>SYNOPSIS</h2>
<pre><code>    use Image::Info qw(image_info);
    $info = image_info("image.avif");
    if($error = $info-&gt;{error}) {
        die "Can't parse image info: $error\n";
    }
    $color = $info-&gt;{color_type};</code></pre><h2>DESCRIPTION</h2>
<p>This module supplies information about AVIF files within the Image::Info system. It supports the basic standard info key names.</p> <h2>SEE ALSO</h2>
<p>Image::Info</p> <h2>AUTHOR</h2>
<p>Andrew Main (Zefram) &lt;zefram@fysh.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2023 Andrew Main (Zefram) &lt;zefram@fysh.org&gt;</p> <h2>LICENSE</h2>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>ACKNOWLEDGEMENT</h2>
<p>The development of this module was funded by Preisvergleich Internet Services AG.</p>
