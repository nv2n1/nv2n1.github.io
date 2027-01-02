---
title: "Image::Info::BMP(3)"
name: "image-info-bmp"
section: "3"
letter: "i"
url: "/docs/linux/man/3-image-info-bmp/"
description: "Image::Info::BMP – Windows Device Independent Bitmap support for Image::Info"
---

<p>Image::Info::BMP – Windows Device Independent Bitmap support for Image::Info</p> <h2>SYNOPSIS</h2>
<pre><code> use Image::Info qw(image_info dim);
 my $info = image_info("image.bmp");
 if (my $error = $info-&gt;{error}) {
     die "Can't parse image info: $error\n";
 }
 my $color = $info-&gt;{color_type};
 my($w, $h) = dim($info);</code></pre><h2>DESCRIPTION</h2>
<p>This module supplies the standard key names except for Gamma, Interlace, LastModificationTime, as well as:</p>
<dl> 
<dt>BMP_ColorsImportant</dt> 
<dd>Specifies the number of color indexes that are required for displaying the bitmap. If this value is zero, all colors are required.</dd> 
<dt>BMP_Origin</dt> 
<dd>If true the bitmap is a bottom-up DIB and its origin is the lower-left corner. Otherwise, the bitmap is a top-down DIB and its origin is the upper-left corner.</dd> 
<dt>ColorPalette</dt> 
<dd>Reference to an array of all colors used. This key is only present if &quot;image_info&quot; is invoked as &quot;image_info($file, ColorPalette=&gt;1)&quot;.</dd> 
<dt>ColorTableSize</dt> 
<dd>The number of colors the image uses. If 0 then this is a true color image. The number of colors <i>available</i> is 2 ^ <b>BitsPerSample</b>.</dd>
</dl> <h2>METHODS</h2> <h3><b>process_file()</b></h3>
<pre>        $info-&gt;process_file($source, $options);
</pre>
<p>Processes one file and sets the found info fields in the $info object.</p> <h2>SEE ALSO</h2>
<p>Image::Info</p> <h2>NOTES</h2>
<p>For more information about BMP see &lt;http://msdn.microsoft.com&gt;.</p>
<p>Random notes:</p>

<pre>  warn if height is negative and compress is not RGB or BITFILEDS (0 or 3)
  ICO and CUR support?
  ### v5
  If bit depth is 0, it relies upon underlying JPG/PNG :-(
  Extra Information
    DWORD        bV5RedMask; 
    DWORD        bV5GreenMask; 
    DWORD        bV5BlueMask; 
    DWORD        bV5AlphaMask; 
    DWORD        bV5CSType; 
    CIEXYZTRIPLE bV5EndPoints; #3*CIEXYZ #CIEXYZ = 3*FXPT2DOT30#FXPT2DOT30 = long
    DWORD        bV5GammaRed; 
    DWORD        bV5GammaGreen; 
    DWORD        bV5GammaBlue; 
    DWORD        bV5Intent; 
    DWORD        bV5ProfileData; 
    DWORD        bV5ProfileSize;
</pre> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>Size mismatch</dt> 
<dd>The image may be correct, but the filesize does not match the internally stored value.</dd>
</dl> <h2>BUGS</h2>
<p>The current implementation only functions on little-endian architectures. Consequently erroneous data concerning compression (including <b>file_ext</b> and <b>file_mime_type</b>) may be reported.</p> <h2>AUTHOR</h2>
<p>Jerrad Pierce &lt;belg4mit@mit.edu&gt;/&lt;webmaster@pthbb.org&gt;</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
