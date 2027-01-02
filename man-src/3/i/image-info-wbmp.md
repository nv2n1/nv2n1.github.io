---
title: "Image::Info::WBMP(3)"
name: "image-info-wbmp"
section: "3"
letter: "i"
url: "/docs/linux/man/3-image-info-wbmp/"
description: "Image::Info::WBMP – WBMP support for Image::Info"
---

<p>Image::Info::WBMP – WBMP support for Image::Info</p> <h2>SYNOPSIS</h2>
<pre><code> use Image::Info qw(dim);
 use Image::Info::WBMP qw(wbmp_image_info);
 my $info = wbmp_image_info("image.xpm");
 if (my $error = $info-&gt;{error}) {
     die "Can't parse image info: $error\n";
 }
 my($w, $h) = dim($info);</code></pre><h2>DESCRIPTION</h2>
<p>wbmp is a magic-less file format, so using Image::Info's &quot;image_info&quot; or &quot;image_type&quot; does not work here. Instead, the user has to determine the file type himself, e.g. by relying on the file suffix or mime type, and use the &quot;wbmp_image_info&quot; function instead. The returned value looks the same like Image::Info's &quot;image_info&quot; and may be used in a call to the &quot;dim&quot; function.</p> <h2>AUTHOR</h2>
<p>Slaven Rezic &lt;srezic@cpan.org&gt;</p>
