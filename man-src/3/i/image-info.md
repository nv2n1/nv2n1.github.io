---
title: "Image::Info(3)"
name: "image-info"
section: "3"
letter: "i"
url: "/docs/linux/man/3-image-info/"
description: "Image::Info – Extract meta information from image files"
---

<p>Image::Info – Extract meta information from image files</p> <h2>SYNOPSIS</h2>
<pre><code> use Image::Info qw(image_info dim);
 my $info = image_info("image.jpg");
 if (my $error = $info-&gt;{error}) {
     die "Can't parse image info: $error\n";
 }
 my $color = $info-&gt;{color_type};
 
 my $type = image_type("image.jpg");
 if (my $error = $type-&gt;{error}) {
     die "Can't determine file type: $error\n";
 }
 die "No gif files allowed!" if $type-&gt;{file_type} eq 'GIF';
 
 my($w, $h) = dim($info);</code></pre><h2>DESCRIPTION</h2>
<p>This module provides functions to extract various kinds of meta information from image files.</p> <h3>EXPORTS</h3>
<p>Exports nothing by default, but can export the following methods on request:</p>

<pre>        image_info
        image_type
        dim
        html_dim
        determine_file_type
</pre> <h3>METHODS</h3>
<p>The following functions are provided by the &quot;Image::Info&quot; module:</p>
<dl> 
<dt>image_info( $file )</dt> 
 
<dt>image_info( \$imgdata )</dt> 
 
<dt>image_info( $file, key =&gt; value,... )</dt> 
<dd>This function takes the name of a file or a file handle as argument and will return one or more hashes (actually hash references) describing the images inside the file. If there is only one image in the file only one hash is returned. In scalar context, only the hash for the first image is returned. <p>In case of error, a hash containing the &quot;error&quot; key will be returned. The corresponding value will be an appropriate error message.</p> <p>If a reference to a scalar is passed as an argument to this function, then it is assumed that this scalar contains the raw image data directly.</p> <p>The image_info() function also take optional key/value style arguments that can influence what information is returned.</p> </dd> 
<dt>image_type( $file )</dt> 
 
<dt>image_type( \$imgdata )</dt> 
<dd>Returns a hash with only one key, &quot;file_type&quot;. The value will be the type of the file. On error, sets the two keys &quot;error&quot; and &quot;Errno&quot;. <p>This function is a dramatically faster alternative to the image_info function for situations in which you <b>only</b> need to find the image type.</p> <p>It uses only the internal file-type detection to do this, and thus does not need to load any of the image type-specific driver modules, and does not access to entire file. It also only needs access to the first 11 bytes of the file.</p> <p>To maintain some level of compatibility with image_info, image_type returns in the same format, with the same error message style. That is, it returns a HASH reference, with the &quot;$type-&gt;{error}&quot; key set if there was an error.</p> <p>On success, the HASH reference will contain the single key &quot;file_type&quot;, which represents the type of the file, expressed as the type code used for the various drivers ('GIF', 'JPEG', 'TIFF' and so on).</p> <p>If there are multiple images within the file they will be ignored, as this function provides only the type of the overall file, not of the various images within it. This function will not return multiple hashes if the file contains multiple images.</p> <p>Of course, in all (or at least effectively all) cases the type of the images inside the file is going to be the same as that of the file itself.</p> </dd> 
<dt>dim( $info_hash )</dt> 
<dd>Takes an hash as returned from image_info() and returns the dimensions ($width, $height) of the image. In scalar context returns the dimensions as a string.</dd> 
<dt>html_dim( $info_hash )</dt> 
<dd>Returns the dimensions as a string suitable for embedding directly into HTML or SVG &lt;img&gt;-tags. E.g.:  <pre>   print &quot;&lt;img src=&quot;...&quot; @{[html_dim($info)]}&gt;\n&quot;;
    </pre> </dd> 
<dt>determine_file_format( $filedata )</dt> 
<dd>Determines the file format from the passed file data (a normal Perl scalar containing the first bytes of the file), and returns either undef for an unknown file format, or a string describing the format, like &quot;BMP&quot; or &quot;JPEG&quot;.</dd>
</dl> <h2>Image descriptions</h2>
<p>The image_info() function returns meta information about each image in the form of a reference to a hash. The hash keys used are in most cases based on the TIFF element names. All lower case keys are mandatory for all file formats and will always be there unless an error occurred (in which case the &quot;error&quot; key will be present.) Mixed case keys will only be present when the corresponding information element is available in the image.</p>
<p>The following key names are common for any image format:</p>
<dl> 
<dt>file_media_type</dt> 
<dd>This is the MIME type that is appropriate for the given file format. The corresponding value is a string like: &quot;image/png&quot; or &quot;image/jpeg&quot;.</dd> 
<dt>file_ext</dt> 
<dd>The is the suggested file name extension for a file of the given file format. The value is a 3 letter, lowercase string like &quot;png&quot;, &quot;jpg&quot;.</dd> 
<dt>width</dt> 
<dd>This is the number of pixels horizontally in the image.</dd> 
<dt>height</dt> 
<dd>This is the number of pixels vertically in the image. (TIFF uses the name ImageLength for this field.)</dd> 
<dt>color_type</dt> 
<dd>The value is a short string describing what kind of values the pixels encode. The value can be one of the following:  <pre>  Gray
  GrayA
  RGB
  RGBA
  CMYK
  YCbCr
  CIELab
    </pre> <p>These names can also be prefixed by &quot;Indexed-&quot; if the image is composed of indexes into a palette. Of these, only &quot;Indexed-RGB&quot; is likely to occur.</p> <p>It is similar to the TIFF field &quot;PhotometricInterpretation&quot;, but this name was found to be too long, so we used the PNG inspired term instead.</p> </dd> 
<dt>resolution</dt> 
<dd>The value of this field normally gives the physical size of the image on screen or paper. When the unit specifier is missing then this field denotes the squareness of pixels in the image. <p>The syntax of this field is:</p>  <pre>   &lt;res&gt; &lt;unit&gt;
   &lt;xres&gt; &quot;/&quot; &lt;yres&gt; &lt;unit&gt;
   &lt;xres&gt; &quot;/&quot; &lt;yres&gt;
    </pre> <p>The &lt;res&gt;, &lt;xres&gt; and &lt;yres&gt; fields are numbers. The &lt;unit&gt; is a string like &quot;dpi&quot;, &quot;dpm&quot; or &quot;dpcm&quot; (denoting &quot;dots per inch/cm/meter).</p> </dd> 
<dt>SamplesPerPixel</dt> 
<dd>This says how many channels there are in the image. For some image formats this number might be higher than the number implied from the &quot;color_type&quot;.</dd> 
<dt>BitsPerSample</dt> 
<dd>This says how many bits are used to encode each of samples. The value is a reference to an array containing numbers. The number of elements in the array should be the same as &quot;SamplesPerPixel&quot;.</dd> 
<dt>Comment</dt> 
<dd>Textual comments found in the file. The value is a reference to an array if there are multiple comments found.</dd> 
<dt>Interlace</dt> 
<dd>If the image is interlaced, then this tells which interlace method is used.</dd> 
<dt>Compression</dt> 
<dd>This tells you which compression algorithm is used.</dd> 
<dt>Gamma</dt> 
<dd>A number.</dd> 
<dt>LastModificationTime</dt> 
<dd>A ISO date string</dd>
</dl> <h2>Supported Image Formats</h2>
<p>The following image file formats are supported:</p>
<dl> 
<dt>AVIF</dt> 
<dd>Supports the basic standard info key names.</dd> 
<dt>BMP</dt> 
<dd>This module supports the Microsoft Device Independent Bitmap format (BMP, DIB, RLE). <p>For more information see Image::Info::BMP.</p> </dd> 
<dt>GIF</dt> 
<dd>Both GIF87a and GIF89a are supported and the version number is found as &quot;GIF_Version&quot; for the first image. GIF files can contain multiple images, and information for all images will be returned if <b>image_info()</b> is called in list context. The Netscape-2.0 extension to loop animation sequences is represented by the &quot;GIF_Loop&quot; key for the first image. The value is either &quot;forever&quot; or a number indicating loop count.</dd> 
<dt>ICO</dt> 
<dd>This module supports the Microsoft Windows Icon Resource format (.ico).</dd> 
<dt>JPEG</dt> 
<dd>For JPEG files we extract information both from &quot;JFIF&quot; and &quot;Exif&quot; application chunks. <p>&quot;Exif&quot; is the file format written by most digital cameras. This encode things like timestamp, camera model, focal length, exposure time, aperture, flash usage, GPS position, etc.</p> <p>The &quot;Exif&quot; spec can be found at: &lt;http://www.exif.org/specifications.html&gt;.</p> <p>The &quot;color_type&quot; element may have the following values: &quot;Gray&quot;, &quot;YCbCr&quot;, and &quot;CMYK&quot;. Note that detecting &quot;RGB&quot; and &quot;YCCK&quot; currently does not work, but will hopefully in future.</p> </dd> 
<dt>PNG</dt> 
<dd>Information from IHDR, PLTE, gAMA, pHYs, tEXt, tIME chunks are extracted. The sequence of chunks are also given by the &quot;PNG_Chunks&quot; key.</dd> 
<dt>PBM/PGM/PPM</dt> 
<dd>All information available is extracted.</dd> 
<dt>SVG</dt> 
<dd>Provides a plethora of attributes and metadata of an SVG vector graphic.</dd> 
<dt>TIFF</dt> 
<dd>The &quot;TIFF&quot; spec can be found at: &lt;http://partners.adobe.com/public/developer/tiff/&gt; <p>The EXIF spec can be found at: &lt;http://www.exif.org/specifications.html&gt;</p> </dd> 
<dt>WBMP</dt> 
<dd>wbmp files have no magic, so cannot be used with the normal Image::Info functions. See Image::Info::WBMP for more information.</dd> 
<dt>WEBP</dt> 
<dd>VP8 (lossy), VP8L (lossless) and VP8X (extended) files are supported. Sets the key &quot;Animation&quot; to true if the file is an animation. Otherwise sets the key &quot;Compression&quot; to either &quot;VP8&quot; or &quot;Lossless&quot;.</dd> 
<dt>XBM</dt> 
<dd>See Image::Info::XBM for details.</dd> 
<dt>XPM</dt> 
<dd>See Image::Info::XPM for details.</dd>
</dl> <h2>CAVEATS</h2>
<p>While this module is fine for parsing basic image information like image type, dimensions and color depth, it is probably not good enough for parsing out more advanced information like EXIF data. If you want an up-to-date and tested EXIF parsing library, please use Image::ExifTool.</p> <h2>SEE ALSO</h2>
<p>Image::Size, Image::ExifTool</p> <h2>AUTHORS</h2>
<p>Copyright 1999-2004 Gisle Aas.</p>
<p>See the CREDITS file for a list of contributors and authors.</p>
<p>Tels - (c) 2006 - 2008.</p>
<p>Current maintainer: Slaven Rezic - (c) 2008 - 2015.</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl v5.8.8 itself.</p>
