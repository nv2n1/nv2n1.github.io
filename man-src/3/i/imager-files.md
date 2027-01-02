---
title: "Imager::Files(3)"
name: "imager-files"
section: "3"
letter: "i"
url: "/docs/linux/man/3-imager-files/"
description: "Imager::Files – working with image files"
---

<p>Imager::Files – working with image files</p> <h2>SYNOPSIS</h2>
<pre><code>  use Imager;
  my $img = ...;
  $img-&gt;write(file=&gt;$filename, type=&gt;$type)
    or die "Cannot write: ",$img-&gt;errstr;
  # type is optional if we can guess the format from the filename
  $img-&gt;write(file =&gt; "foo.png")
    or die "Cannot write: ",$img-&gt;errstr;
  $img = Imager-&gt;new;
  $img-&gt;read(file=&gt;$filename, type=&gt;$type)
    or die "Cannot read: ", $img-&gt;errstr;
  # type is optional if we can guess the type from the file data
  # and we normally can guess
  $img-&gt;read(file =&gt; $filename)
    or die "Cannot read: ", $img-&gt;errstr;
  Imager-&gt;write_multi({ file=&gt; $filename, ... }, @images)
    or die "Cannot write: ", Imager-&gt;errstr;
  my @imgs = Imager-&gt;read_multi(file=&gt;$filename)
    or die "Cannot read: ", Imager-&gt;errstr;
  Imager-&gt;set_file_limits(width=&gt;$max_width, height=&gt;$max_height)
  my @read_types = Imager-&gt;read_types;
  my @write_types = Imager-&gt;write_types;
  # we can write/write_multi to things other than filenames
  my $data;
  $img-&gt;write(data =&gt; \$data, type =&gt; $type) or die;
  open my $fh, "+&gt;:raw", ... ;
  $img-&gt;write(fh =&gt; $fh, type =&gt; $type) or die;
  $img-&gt;write(fd =&gt; fileno($fh), type =&gt; $type) or die;
  # some file types need seek callbacks too
  $img-&gt;write(callback =&gt; \&amp;write_callback, type =&gt; $type) or die;
  # and similarly for read/read_multi
  $img-&gt;read(data =&gt; $data) or die;
  $img-&gt;read(fh =&gt; $fh) or die;
  $img-&gt;read(fd =&gt; fileno($fh)) or die;
  $img-&gt;read(callback =&gt; \&amp;read_callback) or die;
  use Imager 0.68;
  my $img = Imager-&gt;new(file =&gt; $filename)
    or die Imager-&gt;errstr;
  Imager-&gt;add_file_magic(name =&gt; $name, bits =&gt; $bits, mask =&gt; $mask);</code></pre><h2>DESCRIPTION</h2>
<p>You can read and write a variety of images formats, assuming you have the appropriate libraries, and images can be read or written to/from files, file handles, file descriptors, scalars, or through callbacks.</p>
<p>To see which image formats Imager is compiled to support the following code snippet is sufficient:</p>

<pre>  use Imager;
  print join &quot; &quot;, keys %Imager::formats;
</pre>
<p>This will include some other information identifying libraries rather than file formats. For new code you might find the &quot;<b>read_types()</b>&quot; or &quot;<b>write_types()</b>&quot; methods useful.</p>
<dl> 
<dt><b>read()</b></dt> 
<dd>Reading writing to and from files is simple, use the read() method to read an image:  <pre>  my $img = Imager-&gt;new;
  $img-&gt;read(file=&gt;$filename, type=&gt;$type)
    or die &quot;Cannot read $filename: &quot;, $img-&gt;errstr;
    </pre> <p>In most cases Imager can auto-detect the file type, so you can just supply the file name:</p>  <pre>  $img-&gt;read(file =&gt; $filename)
    or die &quot;Cannot read $filename: &quot;, $img-&gt;errstr;
    </pre> <p>The <b>read()</b> method accepts the &quot;allow_incomplete&quot; parameter. If this is non-zero then <b>read()</b> can return true on an incomplete image and set the &quot;i_incomplete&quot; tag.</p> <p>From Imager 0.68 you can supply most <b>read()</b> parameters to the <b>new()</b> method to read the image file on creation. If the read fails, check Imager-&gt;<b>errstr()</b> for the cause:</p>  <pre>  use Imager 0.68;
  my $img = Imager-&gt;new(file =&gt; $filename)
    or die &quot;Cannot read $filename: &quot;, Imager-&gt;errstr;
    </pre> </dd> 
<dt><b>write()</b></dt> 
<dd>and the write() method to write an image:  <pre>  $img-&gt;write(file=&gt;$filename, type=&gt;$type)
    or die &quot;Cannot write $filename: &quot;, $img-&gt;errstr;
    </pre> </dd> 
<dt><b>read_multi()</b></dt> 
<dd>If you're reading from a format that supports multiple images per file, use the read_multi() method:  <pre>  my @imgs = Imager-&gt;read_multi(file=&gt;$filename, type=&gt;$type)
    or die &quot;Cannot read $filename: &quot;, Imager-&gt;errstr;
    </pre> <p>As with the <b>read()</b> method, Imager will normally detect the &quot;type&quot; automatically.</p> </dd> 
<dt><b>write_multi()</b></dt> 
<dd>and if you want to write multiple images to a single file use the write_multi() method:  <pre>  Imager-&gt;write_multi({ file=&gt; $filename, type=&gt;$type }, @images)
    or die &quot;Cannot write $filename: &quot;, Imager-&gt;errstr;
    </pre> </dd> 
<dt><b>read_types()</b></dt> 
<dd>This is a class method that returns a list of the image file types that Imager can read.  <pre>  my @types = Imager-&gt;read_types;
    </pre> <p>These types are the possible values for the &quot;type&quot; parameter, not necessarily the extension of the files you're reading.</p> <p>It is possible for extra file read handlers to be loaded when attempting to read a file, which may modify the list of available read types.</p> </dd> 
<dt><b>write_types()</b></dt> 
<dd>This is a class method that returns a list of the image file types that Imager can write.  <pre>  my @types = Imager-&gt;write_types;
    </pre> <p>Note that these are the possible values for the &quot;type&quot; parameter, not necessarily the extension of the files you're writing.</p> <p>It is possible for extra file write handlers to be loaded when attempting to write a file, which may modify the list of available write types.</p> </dd>
</dl>
<p>When writing, if the &quot;filename&quot; includes an extension that Imager recognizes, then you don't need the &quot;type&quot;, but you may want to provide one anyway. See &quot;Guessing types&quot; for information on controlling this recognition.</p>
<p>The &quot;type&quot; parameter is a lowercase representation of the file type, and can be any of the following:</p>

<pre>  bmp   Windows BitMaP (BMP)
  gif   Graphics Interchange Format (GIF)
  jpeg  JPEG/JFIF
  png   Portable Network Graphics (PNG)
  pnm   Portable aNyMap (PNM)
  raw   Raw
  sgi   SGI .rgb files
  tga   TARGA
  tiff  Tagged Image File Format (TIFF)
</pre>
<p>Support for other formats can be found on CPAN, including:</p>

<pre>  apng        Imager::File::APNG
  avif        Imager::File::AVIF
  heif/heic   Imager::File::HEIF
  qoi         Imager::File::QOI
  webp        Imager::File::WEBP
</pre>
<p>When you read an image, Imager may set some tags, possibly including information about the spatial resolution, textual information, and animation information. See &quot;Tags&quot; in Imager::ImageTypes for specifics.</p>
<p>The <b>open()</b> method is a historical alias for the <b>read()</b> method.</p> <h3>Input and output</h3>
<p>When reading or writing you can specify one of a variety of sources or targets:</p>
<ul> <li>&quot;file&quot; - The &quot;file&quot; parameter is the name of the image file to be written to or read from. If Imager recognizes the extension of the file you do not need to supply a &quot;type&quot;.  <pre>  # write in tiff format
  $image-&gt;write(file =&gt; &quot;example.tif&quot;)
    or die $image-&gt;errstr;
  $image-&gt;write(file =&gt; 'foo.tmp', type =&gt; 'tiff')
    or die $image-&gt;errstr;
  my $image = Imager-&gt;new;
  $image-&gt;read(file =&gt; 'example.tif')
    or die $image-&gt;errstr;
    </pre> </li> <li>&quot;fh&quot; - &quot;fh&quot; is a file handle, typically returned from an &quot;open&quot; call. You should call &quot;binmode&quot; on the handle before passing it to Imager. <p>Imager will set the handle to autoflush to make sure any buffered data is flushed , since Imager will write to the file descriptor (from <b>fileno()</b>) rather than writing at the perl level.</p>  <pre>  $image-&gt;write(fh =&gt; \*STDOUT, type =&gt; 'gif')
    or die $image-&gt;errstr;
  # for example, a file uploaded via CGI.pm
  $image-&gt;read(fd =&gt; $cgi-&gt;param('file')) 
    or die $image-&gt;errstr;
    </pre> </li> <li>&quot;fd&quot; - &quot;fd&quot; is a file descriptor. You can get this by calling the fileno() function on a file handle, or by using one of the standard file descriptor numbers. <p>If you get this from a perl file handle, you may need to flush any buffered output, otherwise it may appear in the output stream after the image.</p>  <pre>  $image-&gt;write(fd =&gt; file(STDOUT), type =&gt; 'gif')
    or die $image-&gt;errstr;
    </pre> </li> <li>&quot;data&quot; - When reading data, &quot;data&quot; is a scalar containing the image file data, or a reference to such a scalar. When writing, &quot;data&quot; is a reference to the scalar to save the image file data to.  <pre>  my $data;
  $image-&gt;write(data =&gt; \$data, type =&gt; 'tiff')
    or die $image-&gt;errstr;
  my $data = $row-&gt;{someblob}; # eg. from a database
  my @images = Imager-&gt;read_multi(data =&gt; $data)
    or die Imager-&gt;errstr;
  # from Imager 0.99
  my @images = Imager-&gt;read_multi(data =&gt; \$data)
    or die Imager-&gt;errstr;
    </pre> </li> <li>&quot;callback&quot;, &quot;readcb&quot;, &quot;writecb&quot;, &quot;seekcb&quot;, &quot;closecb&quot; - Imager will make calls back to your supplied coderefs to read, write and seek from/to/through the image file. See &quot;I/O Callbacks&quot; below for details.</li> <li>&quot;io&quot; - an Imager::IO object.</li>
</ul>
<p> <br/> By default Imager will use buffered I/O when reading or writing an image. You can disabled buffering for output by supplying a &quot;buffered =&gt; 0&quot; parameter to write() or write_multi().</p> <h3>I/O Callbacks</h3>
<p>When reading from a file you can use either &quot;callback&quot; or &quot;readcb&quot; to supply the read callback, and when writing &quot;callback&quot; or &quot;writecb&quot; to supply the write callback.</p>
<p>Whether reading or writing a &quot;TIFF&quot; image, &quot;seekcb&quot; and &quot;readcb&quot; are required.</p>
<p>If a file handler attempts to use &quot;readcb&quot;, &quot;writecb&quot; or &quot;seekcb&quot; and you haven't supplied one, the call will fail, failing the image read or write, returning an error message indicating that the callback is missing:</p>

<pre>  # attempting to read a TIFF image without a seekcb
  open my $fh, &quot;&lt;&quot;, $filename or die;
  my $rcb = sub {
    my $val;
    read($fh, $val, $_[0]) or return &quot;&quot;;
    return $val;
  };
  my $im = Imager-&gt;new(callback =&gt; $rcb)
    or die Imager-&gt;errstr
  # dies with (wrapped here):
  # Error opening file: (Iolayer): Failed to read directory at offset 0:
  # (Iolayer): Seek error accessing TIFF directory: seek callback called
  # but no seekcb supplied
</pre>
<p>You can also provide a &quot;closecb&quot; parameter called when writing the file is complete. If no &quot;closecb&quot; is supplied the default will succeed silently.</p>

<pre>  # contrived
  my $data;
  sub mywrite {
    $data .= unpack(&quot;H*&quot;, shift);
    1;
  }
  Imager-&gt;write_multi({ callback =&gt; \&amp;mywrite, type =&gt; 'gif'}, @images)
    or die Imager-&gt;errstr;
</pre>
<p><i>&quot;readcb&quot;</i><i></i></p>
<p>The read callback is called with 2 parameters:</p>
<ul> <li>&quot;size&quot; - the minimum amount of data required.</li> <li>&quot;maxsize&quot; - previously this was the maximum amount of data returnable - currently it's always the same as &quot;size&quot;</li>
</ul>
<p>Your read callback should return the data as a scalar:</p>
<ul> <li>on success, a string containing the bytes read.</li> <li>on end of file, an empty string</li> <li>on error, &quot;undef&quot;.</li>
</ul>
<p>If your return value contains more data than &quot;size&quot; Imager will panic.</p>
<p>Your return value must not contain any characters over &quot;\xFF&quot; or Imager will panic.</p>
<p><i>&quot;writecb&quot;</i><i></i></p>
<p>Your write callback takes exactly one parameter, a scalar containing the data to be written.</p>
<p>Return true for success.</p>
<p><i>&quot;seekcb&quot;</i><i></i></p>
<p>The seek callback takes 2 parameters, a <i>POSITION</i>, and a <i>WHENCE</i>, defined in the same way as perl's seek function.</p>
<p>Previously you always needed a &quot;seekcb&quot; callback if you called Imager's &quot;<b>read()</b>&quot; or &quot;<b>read_multi()</b>&quot; without a &quot;type&quot; parameter, but this is no longer necessary unless the file handler requires seeking, such as for TIFF files.</p>
<p>Returns the new position in the file, or -1 on failure.</p>
<p><i>&quot;closecb&quot;</i><i></i></p>
<p>You can also supply a &quot;closecb&quot; which is called with no parameters when there is no more data to be written. This could be used to flush buffered data.</p>
<p>Return true on success.</p> <h3>Guessing types</h3>
<p>When writing to a file, if you don't supply a &quot;type&quot; parameter, Imager will attempt to guess it from the file name. This is done by calling the code reference stored in $Imager::FORMATGUESS. This is only done when <b>write()</b> or <b>write_multi()</b> is called with a &quot;file&quot; parameter, or if <b>read()</b> or <b>read_multi()</b> can't determine the type from the file's header.</p>
<p>The default function value of $Imager::FORMATGUESS is &quot;\&amp;Imager::def_guess_type&quot;.</p>
<dl> 
<dt><b>def_guess_type()</b></dt> 
<dd>This is the default function Imager uses to derive a file type from a file name. This is a function, not a method. <p>Accepts a single parameter, the file name, and returns the type or &quot;undef&quot;.</p> </dd>
</dl>
<p>You can replace the function with your own implementation if you have some specialized need. The function takes a single parameter, the name of the file, and should return either a file type or &quot;undef&quot;.</p>

<pre>  # I'm writing jpegs to weird filenames
  local $Imager::FORMATGUESS = sub { 'jpeg' };
</pre>
<p>When reading a file Imager examines the beginning of the file for identifying information. The current implementation attempts to detect the following image types beyond those supported by Imager:</p>

<p>&quot;xpm&quot;, &quot;mng&quot;, &quot;jng&quot;, &quot;ilbm&quot;, &quot;pcx&quot;, &quot;fits&quot;, &quot;psd&quot; (Photoshop), &quot;eps&quot;, Utah &quot;RLE&quot;.</p>
<p>You can now add to the magic database Imager uses for detecting file types:</p>
<dl> 
<dt><b>add_file_magic()</b></dt> 
<dd> <pre>  Imager-&gt;add_file_magic(name =&gt; $name, bits =&gt; $bits, mask =&gt; $mask)
    </pre> <p>Adds to list of magic, the parameters are all required. The parameters are:</p> </dd>
</dl> <ul> <li>&quot;name&quot; - the file type name to return on match.</li> <li>&quot;bits&quot; - a binary string to match.</li> <li>&quot;mask&quot; - a mask controlling which parts of <i>bits</i> are significant.</li>
</ul> <p>While <i>mask</i> is mostly a bit mask, some byte values are translated: The space character is treated as all zeros (&quot;\x00&quot;), and the &quot;x&quot; character as all ones (&quot;\xFF&quot;).</p>
<p>New magic entries take priority over old entries.</p>
<p>You can add more than one magic entry for a given <i>name</i>.</p>

<pre>  Imager-&gt;add_file_magic(name =&gt; &quot;heif&quot;,
                         bits =&gt; &quot;    ftypheif&quot;
                         mask =&gt; &quot;    xxxxxxxx&quot;);
</pre> <h3>Limiting the sizes of images you read</h3>
<dl> 
<dt><b>set_file_limits()</b></dt> 
<dd>In some cases you will be receiving images from an untested source, such as submissions via CGI. To prevent such images from consuming large amounts of memory, you can set limits on the dimensions of images you read from files:</dd>
</dl> <ul> <li>width - limit the width in pixels of the image</li> <li>height - limit the height in pixels of the image</li> <li>bytes - limits the amount of storage used by the image. This depends on the width, height, channels and sample size of the image. For paletted images this is calculated as if the image was expanded to a direct color image.</li>
</ul> <p>To set the limits, call the class method set_file_limits:</p>

<pre>  Imager-&gt;set_file_limits(width=&gt;$max_width, height=&gt;$max_height);
</pre>
<p>You can pass any or all of the limits above, any limits you do not pass are left as they were.</p>
<p>Any limit of zero for width or height is treated as unlimited.</p>
<p>A limit of zero for bytes is treated as one gigabyte, but higher bytes limits can be set explicitly.</p>
<p>By default, the width and height limits are zero, or unlimited. The default memory size limit is one gigabyte.</p>
<p>You can reset all limits to their defaults with the reset parameter:</p>

<pre>  # no limits
  Imager-&gt;set_file_limits(reset=&gt;1);
</pre>
<p>This can be used with the other limits to reset all but the limit you pass:</p>

<pre>  # only width is limited
  Imager-&gt;set_file_limits(reset=&gt;1, width=&gt;100);
  # only bytes is limited
  Imager-&gt;set_file_limits(reset=&gt;1, bytes=&gt;10_000_000);
</pre> <dl> 
<dt><b>get_file_limits()</b></dt> 
<dd>You can get the current limits with the <b>get_file_limits()</b> method:  <pre>  my ($max_width, $max_height, $max_bytes) =
     Imager-&gt;get_file_limits();
    </pre> </dd> 
<dt><b>check_file_limits()</b></dt> 
<dd>Intended for use by file handlers to check that the size of a file is within the limits set by set_file_limits(). <p>Parameters:</p> </dd>
</dl> <ul> <li>&quot;width&quot;, &quot;height&quot; - the width and height of the image in pixels. Must be a positive integer. Required.</li> <li>&quot;channels&quot; - the number of channels in the image, including the alpha channel if any. Must be a positive integer between 1 and 4 inclusive. Default: 3.</li> <li>&quot;sample_size&quot; - the number of bytes stored per sample. Must be a positive integer or &quot;float&quot;. Note that this should be the sample size of the Imager image you will be creating, not the sample size in the source, eg. if the source has 32-bit samples this should be &quot;float&quot; since Imager doesn't have 32-bit/sample images.</li>
</ul>  <h2>TYPE SPECIFIC INFORMATION</h2>
<p>The different image formats can write different image type, and some have different options to control how the images are written.</p>
<p>When you call write() or write_multi() with an option that has the same name as a tag for the image format you're writing, then the value supplied to that option will be used to set the corresponding tag in the image. Depending on the image format, these values will be used when writing the image.</p>
<p>This replaces the previous options that were used when writing GIF images. Currently if you use an obsolete option, it will be converted to the equivalent tag and Imager will produced a warning. You can suppress these warnings by calling the Imager::init() function with the &quot;warn_obsolete&quot; option set to false:</p>

<pre>  Imager::init(warn_obsolete=&gt;0);
</pre>
<p>At some point in the future these obsolete options will no longer be supported.</p> <h3>PNM (Portable aNy Map)</h3>
<p>Imager can write &quot;PGM&quot; (Portable Gray Map) and &quot;PPM&quot; (Portable PixMaps) files, depending on the number of channels in the image. Currently the images are written in binary formats. Only 1 and 3 channel images can be written, including 1 and 3 channel paletted images.</p>

<pre>  $img-&gt;write(file=&gt;'foo.ppm') or die $img-&gt;errstr;
</pre>
<p>Imager can read both the ASCII and binary versions of each of the &quot;PBM&quot; (Portable BitMap), &quot;PGM&quot; and &quot;PPM&quot; formats.</p>

<pre>  $img-&gt;read(file=&gt;'foo.ppm') or die $img-&gt;errstr;
</pre>
<p>PNM does not support the spatial resolution tags.</p>
<p>The following tags are set when reading a PNM file:</p>
<ul> <li> <br/> &quot;pnm_maxval&quot; - the &quot;maxvals&quot; number from the PGM/PPM header. Always set to 2 for a &quot;PBM&quot; file.</li> <li> <br/> &quot;pnm_type&quot; - the type number from the &quot;PNM&quot; header, 1 for ASCII &quot;PBM&quot; files, 2 for ASCII &quot;PGM&quot; files, 3 for ASCII c&lt;PPM&gt; files, 4 for binary &quot;PBM&quot; files, 5 for binary &quot;PGM&quot; files, 6 for binary &quot;PPM&quot; files.</li>
</ul>
<p>The following tag is checked when writing an image with more than 8-bits/sample:</p>
<dl> 
<dt>•</dt> 
<dd>pnm_write_wide_data - if this is non-zero then <b>write()</b> can write &quot;PGM&quot;/&quot;PPM&quot; files with 16-bits/sample. Some applications, for example GIMP 2.2, and tools can only read 8-bit/sample binary PNM files, so Imager will only write a 16-bit image when this tag is non-zero.</dd>
</dl> <h3>JPEG</h3>
<p>You can supply a &quot;jpegquality&quot; parameter ranging from 0 (worst quality) to 100 (best quality) when writing a JPEG file, which defaults to 75.</p>

<pre>  $img-&gt;write(file=&gt;'foo.jpg', jpegquality=&gt;90) or die $img-&gt;errstr;
</pre>
<p>If you write an image with an alpha channel to a JPEG file then it will be composed against the background set by the &quot;i_background&quot; parameter (or tag), or black if not supplied.</p>
<p>Imager will read a gray scale JPEG as a 1 channel image and a color JPEG as a 3 channel image.</p>

<pre>  $img-&gt;read(file=&gt;'foo.jpg') or die $img-&gt;errstr;
</pre>
<p>The following tags are set in a JPEG image when read, and can be set to control output:</p>
<ul> <li>&quot;jpeg_density_unit&quot; - The value of the density unit field in the &quot;JFIF&quot; header. This is ignored on writing if the &quot;i_aspect_only&quot; tag is non-zero. <p>The &quot;i_xres&quot; and &quot;i_yres&quot; tags are expressed in pixels per inch no matter the value of this tag, they will be converted to/from the value stored in the JPEG file.</p> </li> <li>&quot;jpeg_density_unit_name&quot; - This is set when reading a JPEG file to the name of the unit given by &quot;jpeg_density_unit&quot;. Possible results include &quot;inch&quot;, &quot;centimeter&quot;, &quot;none&quot; (the &quot;i_aspect_only&quot; tag is also set reading these files). If the value of &quot;jpeg_density_unit&quot; is unknown then this tag isn't set.</li> <li>&quot;jpeg_comment&quot; - Text comment.</li> <li>&quot;jpeg_progressive&quot; - Whether the JPEG file is a progressive file. (Imager 0.84)</li>
</ul>
<p>JPEG supports the spatial resolution tags &quot;i_xres&quot;, &quot;i_yres&quot; and &quot;i_aspect_only&quot;.</p>
<p>You can also set the following tags when writing to an image, they are not set in the image when reading:</p>
<ul> <li>&quot;jpeg_optimize&quot; - set to a non-zero integer to compute optimal Huffman coding tables for the image. This will increase memory usage and processing time (about 12% in my simple tests) but can significantly reduce file size without a loss of quality.</li> <li>&quot;jpeg_compress_profile&quot; - set to either &quot;fastest&quot;, the default, or only with &quot;MozJPEG&quot;, to &quot;max&quot;. Setting this to any other value will cause an error, failing the <b>write()</b> call. Setting this to &quot;max&quot; without &quot;MozJPEG&quot; will cause an error.  <pre>  use Imager::File::JPEG;
  my $prof = Imager::File::JPEG-&gt;is_mozjpeg ? &quot;max&quot; : &quot;fastest&quot;;
  $im-&gt;write(file =&gt; &quot;foo.jpeg&quot;, jpeg_compress_profile =&gt; $prof)
     or die $im-&gt;errstr;
    </pre> <p>Note that unlike &quot;MozJPEG&quot;, Imager always defaults to &quot;fastest&quot;.</p> </li> <li>&quot;jpeg_tune&quot; - corresponds to the &quot;MozJPEG&quot; &quot;cjpeg&quot; &quot;-tune&quot; parameters, this can be any of:</li>
</ul> <ul> <li>&quot;psnr&quot;</li> <li>&quot;ssim&quot;</li> <li>&quot;ms-ssim&quot;</li> <li>&quot;hvs-psnr&quot;</li>
</ul> <p>These set the same values as the &quot;jpeg_base_quant_tbl_idx&quot;, &quot;jpeg_lambda_log_scale1&quot;, &quot;jpeg_lambda_log_scale2&quot; and &quot;jpeg_use_lambda_weight_tbl&quot; tags, which can override the values set by &quot;jpeg_tune&quot;.</p>
<p>Unlike &quot;cjpeg&quot; &quot;-tune&quot;, &quot;jpeg_tune&quot; doesn't force the quality to 75.</p>
<p>Requires that Imager::File::JPEG was built with &quot;MozJPEG&quot;.</p> <ul> <li>&quot;jpeg_arithmetic&quot; - if set to non-zero, use arithmetic coding when writing the image. This requires that the &quot;libjpeg&quot; variant that Imager::File::JPEG was built with had encode support for arithmetic coding enabled when it was built.</li> <li>  <p>&quot;jpeg_jfif&quot; - if set to zero, disable writing the JFIF header even if one is technically required, which it is for the color spaces Imager works with. This saves 18 bytes in the output file and most applications including web browsers will successfully read the file, but your experience may differ.</p> <p>This will prevent the &quot;i_xres&quot;, &quot;i_yres&quot; and &quot;jpeg_density_units&quot; tags from having an effect.</p> </li> <li>&quot;jpeg_smooth&quot; - if set to a value from 1 to 100 apply smoothing to the image to eliminate dithering noise (without modifying the Imager image). Default: 0 (no smoothing).</li> <li>  <p>&quot;jpeg_restart&quot; - if set to a plain integer &quot;N&quot;, generate a JPEG restart marker every &quot;N&quot; rows, if set to an integer followed by &quot;B&quot;, generate a JPEG restart marker every &quot;N&quot; MCUs, the 8x8 pixel blocks that make up a JPEG image. Note that if this is specified in rows it will be translated to MCUs by &quot;libjpeg&quot;.</p> <p>This allows a decoder to recover from corruption, but it makes the file slightly larger.</p> <p>Default: 0, no restart markers are produced.</p> </li> <li>  <p>&quot;jpeg_sample&quot; - control subsampling of the YCbCr components, equivalent to the &quot;-sample&quot; parameter for &quot;cjpeg&quot;.</p> <p>Default: &quot;2x2,1x1,1x1&quot;, default 4:2:0 JPEG subsampling.</p> </li>
</ul>
<p>The following options can be set on writing with &quot;MozJPEG&quot; and correspond directly to the API options described in the &quot;MozJPEG&quot; <i>README-mozilla.txt</i>. Attempting to set them when Imager::File::JPEG has been built with another &quot;libjpeg&quot; will result in an error.</p>
<dl> 
<dt>•</dt> 
<dd>&quot;jpeg_optimize_scans&quot;, &quot;jpeg_trellis_quant&quot;, &quot;jpeg_trellis_quant_dc&quot;, &quot;jpeg_tresllis_eob_opt&quot;, &quot;jpeg_use_lambda_weight_tbl&quot;, &quot;jpeg_use_scans_in_trellis&quot;, &quot;jpeg_overshoot_deringing&quot; - boolean options, set to 0 or 1. <p>&quot;jpeg_lambda_log_scale1&quot;, &quot;jpeg_lambda_log_scale2&quot;, &quot;jpeg_trellis_delta_dc_weight&quot; - integer options.</p> <p>&quot;jpeg_trellis_freq_split&quot;, &quot;jpeg_trellis_num_loops&quot;, &quot;jpeg_base_quant_tbl_idx&quot;, &quot;jpeg_dc_scan_opt_mode&quot; - floating point options.</p> </dd>
</dl>
<p>When reading a JPEG image, the following tag will be set, and ignored on writing:</p>
<dl> 
<dt>•</dt> 
<dd>&quot;jpeg_read_arithmetic&quot; - the image had been written with arithmetic coding. This uses a separate name from writing to avoid arithmetic coding from being accidentally propagated to a file that might need to be read by an implementation without arithmetic coding support.</dd>
</dl>
<p>If an &quot;APP1&quot; block containing EXIF information is found, then any of the following tags can be set when reading a JPEG image:</p>

<p>exif_aperture exif_artist exif_brightness exif_color_space exif_contrast exif_copyright exif_custom_rendered exif_date_time exif_date_time_digitized exif_date_time_original exif_digital_zoom_ratio exif_exposure_bias exif_exposure_index exif_exposure_mode exif_exposure_program exif_exposure_time exif_f_number exif_flash exif_flash_energy exif_flashpix_version exif_focal_length exif_focal_length_in_35mm_film exif_focal_plane_resolution_unit exif_focal_plane_x_resolution exif_focal_plane_y_resolution exif_gain_control exif_image_description exif_image_unique_id exif_iso_speed_rating exif_make exif_max_aperture exif_metering_mode exif_model exif_orientation exif_related_sound_file exif_resolution_unit exif_saturation exif_scene_capture_type exif_sensing_method exif_sharpness exif_shutter_speed exif_software exif_spectral_sensitivity exif_sub_sec_time exif_sub_sec_time_digitized exif_sub_sec_time_original exif_subject_distance exif_subject_distance_range exif_subject_location exif_tag_light_source exif_user_comment exif_version exif_white_balance exif_x_resolution exif_y_resolution</p>
<p>The following derived tags can also be set when reading a JPEG image:</p>

<p>exif_color_space_name exif_contrast_name exif_custom_rendered_name exif_exposure_mode_name exif_exposure_program_name exif_flash_name exif_focal_plane_resolution_unit_name exif_gain_control_name exif_light_source_name exif_metering_mode_name exif_resolution_unit_name exif_saturation_name exif_scene_capture_type_name exif_sensing_method_name exif_sharpness_name exif_subject_distance_range_name exif_white_balance_name</p>
<p>The derived tags are for enumerated fields, when the value for the base field is valid then the text that appears in the EXIF specification for that value appears in the derived field. So for example if &quot;exf_metering_mode&quot; is 5 then &quot;exif_metering_mode_name&quot; is set to &quot;Pattern&quot;.</p>
<p>eg.</p>

<pre>  my $image = Imager-&gt;new;
  $image-&gt;read(file =&gt; 'exiftest.jpg')
    or die &quot;Cannot load image: &quot;, $image-&gt;errstr;
  print $image-&gt;tags(name =&gt; &quot;exif_image_description&quot;), &quot;\n&quot;;
  print $image-&gt;tags(name =&gt; &quot;exif_exposure_mode&quot;), &quot;\n&quot;;
  print $image-&gt;tags(name =&gt; &quot;exif_exposure_mode_name&quot;), &quot;\n&quot;;
  # for the exiftest.jpg in the Imager distribution the output would be:
  Imager Development Notes
  0
  Auto exposure
</pre>
<p>Imager will not write EXIF tags to any type of image, if you need more advanced EXIF handling, consider Image::ExifTool.</p>
<dl> 
<dt><b>parseiptc()</b></dt> 
<dd>Historically, Imager saves IPTC data when reading a JPEG image, the <b>parseiptc()</b> method returns a list of key/value pairs resulting from a simple decoding of that data. <p>Any future IPTC data decoding is likely to go into tags.</p> </dd>
</dl> <h3>GIF</h3>
<p>When writing one of more GIF images you can use the same Quantization Options as you can when converting an RGB image into a paletted image.</p>
<p>When reading a GIF all of the sub-images are combined using the screen size and image positions into one big image, producing an RGB image. This may change in the future to produce a paletted image where possible.</p>
<p>When you read a single GIF with &quot;$img-&gt;read()&quot; you can supply a reference to a scalar in the &quot;colors&quot; parameter, if the image is read the scalar will be filled with a reference to an anonymous array of Imager::Color objects, representing the palette of the image. This will be the first palette found in the image. If you want the palettes for each of the images in the file, use read_multi() and use the getcolors() method on each image.</p>
<p>GIF does not support the spatial resolution tags.</p>
<p>Imager will set the following tags in each image when reading, and can use most of them when writing to GIF:</p>
<ul> <li>gif_left - the offset of the image from the left of the &quot;screen&quot; (&quot;Image Left Position&quot;)</li> <li>gif_top - the offset of the image from the top of the &quot;screen&quot; (&quot;Image Top Position&quot;)</li> <li>gif_interlace - non-zero if the image was interlaced (&quot;Interlace Flag&quot;)</li> <li>gif_screen_width, gif_screen_height - the size of the logical screen. When writing this is used as the minimum. If any image being written would extend beyond this then the screen size is extended. (&quot;Logical Screen Width&quot;, &quot;Logical Screen Height&quot;).</li> <li>gif_local_map - Non-zero if this image had a local color map. If set for an image when writing the image is quantized separately from the other images in the file.</li> <li>gif_background - The index in the global color map of the logical screen's background color. This is only set if the current image uses the global color map. You can set this on write too, but for it to choose the color you want, you will need to supply only paletted images and set the &quot;gif_eliminate_unused&quot; tag to 0.</li> <li>gif_trans_index - The index of the color in the color map used for transparency. If the image has a transparency then it is returned as a 4 channel image with the alpha set to zero in this palette entry. This value is not used when writing. (&quot;Transparent Color Index&quot;)</li> <li>gif_trans_color - A reference to an Imager::Color object, which is the color to use for the palette entry used to represent transparency in the palette. You need to set the &quot;transp&quot; option (see &quot;Quantization options&quot; in Imager::ImageTypes) for this value to be used.</li> <li>gif_delay - The delay until the next frame is displayed, in 1/100 of a second. (&quot;Delay Time&quot;).</li> <li>gif_user_input - whether or not a user input is expected before continuing (view dependent) (&quot;User Input Flag&quot;).</li> <li>gif_disposal - how the next frame is displayed (&quot;Disposal Method&quot;)</li> <li>gif_loop - the number of loops from the Netscape Loop extension. This may be zero to loop forever.</li> <li>gif_comment - the first block of the first GIF comment before each image.</li> <li>gif_eliminate_unused - If this is true, when you write a paletted image any unused colors will be eliminated from its palette. This is set by default.</li> <li>gif_colormap_size - the original size of the color map for the image. The color map of the image may have been expanded to include out of range color indexes.</li>
</ul>
<p>Where applicable, the (&quot;name&quot;) is the name of that field from the &quot;GIF89&quot; standard.</p>
<p>The following GIF writing options are obsolete, you should set the corresponding tag in the image, either by using the tags functions, or by supplying the tag and value as options.</p>
<ul> <li>gif_each_palette - Each image in the GIF file has it's own palette if this is non-zero. All but the first image has a local color table (the first uses the global color table. <p>Use &quot;gif_local_map&quot; in new code.</p> </li> <li>interlace - The images are written interlaced if this is non-zero. <p>Use &quot;gif_interlace&quot; in new code.</p> </li> <li>gif_delays - A reference to an array containing the delays between images, in 1/100 seconds. <p>Use &quot;gif_delay&quot; in new code.</p> </li> <li>gif_positions - A reference to an array of references to arrays which represent screen positions for each image. <p>New code should use the &quot;gif_left&quot; and &quot;gif_top&quot; tags.</p> </li> <li>gif_loop_count - If this is non-zero the Netscape loop extension block is generated, which makes the animation of the images repeat. <p>This is currently unimplemented due to some limitations in &quot;giflib&quot;.</p> </li>
</ul>
<p>You can supply a &quot;page&quot; parameter to the read() method to read some page other than the first. The page is 0 based:</p>

<pre>  # read the second image in the file
  $image-&gt;read(file=&gt;&quot;example.gif&quot;, page=&gt;1)
    or die &quot;Cannot read second page: &quot;,$image-&gt;errstr,&quot;\n&quot;;
</pre>
<p>Before release 0.46, Imager would read multiple image GIF image files into a single image, overlaying each of the images onto the virtual GIF screen.</p>
<p>As of 0.46 the default is to read the first image from the file, as if called with &quot;page =&gt; 0&quot;.</p>
<p>You can return to the previous behavior by calling read with the &quot;gif_consolidate&quot; parameter set to a true value:</p>

<pre>  $img-&gt;read(file=&gt;$some_gif_file, gif_consolidate=&gt;1);
</pre>
<p>As with the <b>to_paletted()</b> method, if you supply a colors parameter as a reference to an array, this will be filled with Imager::Color objects of the color table generated for the image file.</p> <h3>TIFF (Tagged Image File Format)</h3>
<p>Imager can write images to either paletted or RGB TIFF images, depending on the type of the source image.</p>
<p>When writing direct color images to TIFF the sample size of the output file depends on the input:</p>
<ul> <li>double/sample - written as 32-bit/sample TIFF</li> <li>16-bit/sample - written as 16-bit/sample TIFF</li> <li>8-bit/sample - written as 8-bit/sample TIFF</li>
</ul>
<p>For paletted images:</p>
<ul> <li>&quot;$img-&gt;is_bilevel&quot; is true - the image is written as bi-level</li> <li>otherwise - image is written as paletted.</li>
</ul>
<p>If you are creating images for faxing you can set the <i>class</i> parameter set to &quot;fax&quot;. By default the image is written in fine mode, but this can be overridden by setting the <i>fax_fine</i> parameter to zero. Since a fax image is bi-level, Imager uses a threshold to decide if a given pixel is black or white, based on a single channel. For gray scale images channel 0 is used, for color images channel 1 (green) is used. If you want more control over the conversion you can use $img-&gt;<b>to_paletted()</b> to product a bi-level image. This way you can use dithering:</p>

<pre>  my $bilevel = $img-&gt;to_paletted(make_colors =&gt; 'mono',
                                  translate =&gt; 'errdiff',
                                  errdiff =&gt; 'stucki');
</pre>
<ul> <li>&quot;class&quot; - If set to 'fax' the image will be written as a bi-level fax image.</li> <li>&quot;fax_fine&quot; - By default when &quot;class&quot; is set to 'fax' the image is written in fine mode, you can select normal mode by setting &quot;fax_fine&quot; to 0.</li>
</ul>
<p>Imager should be able to read any TIFF image you supply. Paletted TIFF images are read as paletted Imager images, since paletted TIFF images have 16-bits/sample (48-bits/color) this means the bottom 8-bits are lost, but this shouldn't be a big deal.</p>
<p>TIFF supports the spatial resolution tags. See the &quot;tiff_resolutionunit&quot; tag for some extra options.</p>
<p>As of Imager 0.62 Imager reads:</p>
<ul> <li>8-bit/sample gray, RGB or CMYK images, including a possible alpha channel as an 8-bit/sample image.</li> <li>16-bit gray, RGB, or CMYK image, including a possible alpha channel as a 16-bit/sample image.</li> <li>32-bit gray, RGB image, including a possible alpha channel as a double/sample image.</li> <li>bi-level images as paletted images containing only black and white, which other formats will also write as bi-level.</li> <li>tiled paletted images are now handled correctly</li> <li>other images are read using &quot;tifflib&quot;'s RGBA interface as 8-bit/sample images.</li>
</ul>
<p>The following tags are set in a TIFF image when read, and can be set to control output:</p>
<ul> <li>&quot;tiff_compression&quot; - When reading an image this is set to the numeric value of the TIFF compression tag. <p>On writing you can set this to either a numeric compression tag value, or one of the following values:</p>  <pre>  Ident     Number  Description
  none         1    No compression
  packbits   32773  Macintosh RLE
  ccittrle     2    CCITT RLE
  fax3         3    CCITT Group 3 fax encoding (T.4)
  t4           3    As above
  fax4         4    CCITT Group 4 fax encoding (T.6)
  t6           4    As above
  lzw          5    LZW
  jpeg         7    JPEG
  zip          8    Deflate (GZIP) Non-standard
  deflate      8    As above.
  oldzip     32946  Deflate with an older code.
  ccittrlew  32771  Word aligned CCITT RLE
    </pre> <p>In general a compression setting will be ignored where it doesn't make sense, eg. &quot;jpeg&quot; will be ignored for compression if the image is being written as bilevel.</p> <p>Imager attempts to check that your build of &quot;libtiff&quot; supports the given compression, and will fallback to &quot;packbits&quot; if it isn't enabled. eg. older distributions didn't include LZW compression, and JPEG compression is only available if &quot;libtiff&quot; is configured with &quot;libjpeg&quot;'s location.</p>  <pre>  $im-&gt;write(file =&gt; 'foo.tif', tiff_compression =&gt; 'lzw')
    or die $im-&gt;errstr;
    </pre> </li> <li>&quot;tags, tiff_jpegquality&quot;&quot;tiff_jpegquality&quot; - If &quot;tiff_compression&quot; is &quot;jpeg&quot; then this can be a number from 1 to 100 giving the JPEG compression quality. High values are better quality and larger files.</li> <li> <br/> &quot;tiff_resolutionunit&quot; - The value of the &quot;ResolutionUnit&quot; tag. This is ignored on writing if the i_aspect_only tag is non-zero. <p>The &quot;i_xres&quot; and &quot;i_yres&quot; tags are expressed in pixels per inch no matter the value of this tag, they will be converted to/from the value stored in the TIFF file.</p> </li> <li> <br/> &quot;tiff_resolutionunit_name&quot; - This is set when reading a TIFF file to the name of the unit given by &quot;tiff_resolutionunit&quot;. Possible results include &quot;inch&quot;, &quot;centimeter&quot;, &quot;none&quot; (the &quot;i_aspect_only&quot; tag is also set reading these files) or &quot;unknown&quot;.</li> <li> <br/> &quot;tiff_bitspersample&quot; - Bits per sample from the image. This value is not used when writing an image, it is only set on a read image.</li> <li> <br/> &quot;tiff_photometric&quot; - Value of the &quot;PhotometricInterpretation&quot; tag from the image. This value is not used when writing an image, it is only set on a read image.</li> <li>&quot;tiff_documentname&quot;, &quot;tiff_imagedescription&quot;, &quot;tiff_make&quot;, &quot;tiff_model&quot;, &quot;tiff_pagename&quot;, &quot;tiff_software&quot;, &quot;tiff_datetime&quot;, &quot;tiff_artist&quot;, &quot;tiff_hostcomputer&quot; - Various strings describing the image. &quot;tiff_datetime&quot; must be formatted as &quot;YYYY:MM:DD HH:MM:SS&quot;. These correspond directly to the mixed case names in the TIFF specification. These are set in images read from a TIFF and saved when writing a TIFF image.</li>
</ul>
<p>You can supply a &quot;page&quot; parameter to the read() method to read some page other than the first. The page is 0 based:</p>

<pre>  # read the second image in the file
  $image-&gt;read(file=&gt;&quot;example.tif&quot;, page=&gt;1)
    or die &quot;Cannot read second page: &quot;,$image-&gt;errstr,&quot;\n&quot;;
</pre>
<p>If you read an image with multiple alpha channels, then only the first alpha channel will be read.</p>
<p>When reading a &quot;TIFF&quot; image with callbacks, the &quot;seekcb&quot; callback parameter is also required.</p>
<p>When writing a &quot;TIFF&quot; image with callbacks, the &quot;seekcb&quot; and &quot;readcb&quot; parameters are also required.</p>
<p>&quot;TIFF&quot; is a random access file format, it cannot be read from or written to unseekable streams such as pipes or sockets.</p> <h3>BMP (Windows Bitmap)</h3>
<p>Imager can write 24-bit RGB, and 8, 4 and 1-bit per pixel paletted Windows BMP files. Currently you cannot write compressed BMP files with Imager.</p>
<p>Imager can read 24-bit RGB, and 8, 4 and 1-bit perl pixel paletted Windows BMP files. There is some support for reading 16-bit per pixel images, but I haven't found any for testing.</p>
<p>BMP has no support for multiple image files.</p>
<p>BMP files support the spatial resolution tags, but since BMP has no support for storing only an aspect ratio, if &quot;i_aspect_only&quot; is set when you write the &quot;i_xres&quot; and &quot;i_yres&quot; values are scaled so the smaller is 72 DPI.</p>
<p>The following tags are set when you read an image from a BMP file:</p>
<dl> 
<dt>bmp_compression</dt> 
<dd>The type of compression, if any. This can be any of the following values:</dd>
</dl> <dl> 
<dt>BI_RGB (0)</dt> 
<dd>Uncompressed.</dd> 
<dt>BI_RLE8 (1)</dt> 
<dd>8-bits/pixel paletted value RLE compression.</dd> 
<dt>BI_RLE4 (2)</dt> 
<dd>4-bits/pixel paletted value RLE compression.</dd> 
<dt>BI_BITFIELDS (3)</dt> 
<dd>Packed RGB values.</dd>
</dl> 
<dl> 
<dt>bmp_compression_name</dt> 
<dd>The bmp_compression value as a BI_* string</dd> 
<dt>bmp_important_colors</dt> 
<dd>The number of important colors as defined by the writer of the image.</dd> 
<dt>bmp_used_colors</dt> 
<dd>Number of color used from the BMP header</dd> 
<dt>bmp_filesize</dt> 
<dd>The file size from the BMP header</dd> 
<dt>bmp_bit_count</dt> 
<dd>Number of bits stored per pixel. (24, 8, 4 or 1)</dd>
</dl> <h3>TGA (Targa)</h3>
<p>When storing Targa images RLE compression can be activated with the &quot;compress&quot; parameter, the &quot;idstring&quot; parameter can be used to set the Targa comment field and the &quot;wierdpack&quot; option can be used to use the 15 and 16 bit Targa formats for RGB and RGBA data. The 15 bit format has 5 of each red, green and blue. The 16 bit format in addition allows 1 bit of alpha. The most significant bits are used for each channel.</p>
<p>Tags:</p>
<dl> 
<dt>tga_idstring</dt> 
 
<dt>tga_bitspp</dt> 
 
<dt>compressed</dt> 

</dl> <h3>RAW</h3>
<p>When reading raw images you need to supply the width and height of the image in the &quot;xsize&quot; and &quot;ysize&quot; options:</p>

<pre>  $img-&gt;read(file=&gt;'foo.raw', xsize=&gt;100, ysize=&gt;100)
    or die &quot;Cannot read raw image\n&quot;;
</pre>
<p>If your input file has more channels than you want, or (as is common), junk in the fourth channel, you can use the &quot;raw_datachannels&quot; and &quot;raw_storechannels&quot; options to control the number of channels in your input file and the resulting channels in your image. For example, if your input image uses 32-bits per pixel with red, green, blue and junk values for each pixel you could do:</p>

<pre>  $img-&gt;read(file=&gt;'foo.raw', xsize =&gt; 100, ysize =&gt; 100,
             raw_datachannels =&gt; 4, raw_storechannels =&gt; 3,
             raw_interleave =&gt; 0)
    or die &quot;Cannot read raw image\n&quot;;
</pre>
<p>In general, if you supply &quot;raw_storechannels&quot; you should also supply &quot;raw_datachannels&quot;</p>
<p>Read parameters:</p>
<dl> 
<dt>•</dt> 
<dd>&quot;raw_interleave&quot; - controls the ordering of samples within the image. Default: 1. Alternatively and historically spelled &quot;interleave&quot;. Possible values:</dd>
</dl> <ul> <li>0 - samples are pixel by pixel, so all samples for the first pixel, then all samples for the second pixel and so on. eg. for a four pixel scan line the channels would be laid out as:  <pre>  012012012012
    </pre> </li> <li>1 - samples are line by line, so channel 0 for the entire scan line is followed by channel 1 for the entire scan line and so on. eg. for a four pixel scan line the channels would be laid out as:  <pre>  000011112222
    </pre> <p>This is the default.</p> </li>
</ul> <p>Unfortunately, historically, the default &quot;raw_interleave&quot; for read has been 1, while writing only supports the &quot;raw_interleave&quot; = 0 format.</p>
<p>For future compatibility, you should always supply the &quot;raw_interleave&quot; (or &quot;interleave&quot;) parameter. As of 0.68, Imager will warn if you attempt to read a raw image without a &quot;raw_interleave&quot; parameter.</p> <ul> <li>&quot;raw_storechannels&quot; - the number of channels to store in the image. Range: 1 to 4. Default: 3. Alternatively and historically spelled &quot;storechannels&quot;.</li> <li>&quot;raw_datachannels&quot; - the number of channels to read from the file. Range: 1 or more. Default: 3. Alternatively and historically spelled &quot;datachannels&quot;.</li>
</ul>

<pre>  $img-&gt;read(file=&gt;'foo.raw', xsize=100, ysize=&gt;100, raw_interleave=&gt;1)
    or die &quot;Cannot read raw image\n&quot;;
</pre> <h3>PNG</h3>
<p><i>PNG Image modes</i></p>
<p>PNG files can be read and written in the following modes:</p>
<ul> <li>bi-level - written as a 1-bit per sample gray scale image</li> <li>paletted - Imager gray scale paletted images are written as RGB paletted images. PNG palettes can include alpha values for each entry and this is honored as an Imager four channel paletted image.</li> <li>8 and 16-bit per sample gray scale, optionally with an alpha channel.</li> <li>8 and 16-bit per sample RGB, optionally with an alpha channel.</li>
</ul>
<p>Unlike GIF, there is no automatic conversion to a paletted image, since PNG supports direct color.</p>
<p><i>PNG Text tags</i></p>
<p>Text tags are retrieved from and written to PNG &quot;tEXT&quot; or &quot;zTXT&quot; chunks. The following standard tags from the PNG specification are directly supported:</p>
<ul> <li>&quot;i_comment&quot; - keyword of &quot;Comment&quot;.</li> <li>&quot;png_author&quot; - keyword &quot;Author&quot;.</li> <li>&quot;png_copyright&quot; - keyword &quot;Copyright&quot;.</li> <li>&quot;png_creation_time&quot; - keyword &quot;Creation Time&quot;.</li> <li>&quot;png_description&quot; - keyword &quot;Description&quot;.</li> <li>&quot;png_disclaimer&quot; - keyword &quot;Disclaimer&quot;.</li> <li>&quot;png_software&quot; - keyword &quot;Software&quot;.</li> <li>&quot;png_title&quot; - keyword &quot;Title&quot;.</li> <li>&quot;png_warning&quot; - keyword &quot;Warning&quot;.</li>
</ul>
<p>Each of these tags has a corresponding &quot;<i>base-tag-name</i>_compressed&quot; tag, eg. &quot;png_comment_compressed&quot;. When reading, if the PNG chunk is compressed this tag will be set to 1, but is otherwise unset. When writing, Imager will honor the compression tag if set and non-zero, otherwise the chunk text will be compressed if the value is longer than 1000 characters, as recommended by the &quot;libpng&quot; documentation.</p>
<p>PNG &quot;tEXT&quot; or &quot;zTXT&quot; chunks outside of those above are read into or written from Imager tags named like:</p>
<ul> <li>&quot;png_text<i>N</i>_key&quot; - the key for the text chunk. This can be 1 to 79 characters, may not contain any leading, trailing or consecutive spaces, and may contain only Latin-1 characters from 32-126, 161-255.</li> <li>&quot;png_text<i>N</i>_text&quot; - the text for the text chunk. This may not contain any &quot;NUL&quot; characters.</li> <li>&quot;png_text<i>N</i>_compressed&quot; - whether or not the text chunk is compressed. This behaves similarly to the &quot;<i>base-tag-name</i>_compressed&quot; tags described above.</li>
</ul>
<p>Where <i>N</i> starts from 0. When writing both the &quot;..._key&quot; and &quot;..._text&quot; tags must be present or the write will fail. If the key or text do not satisfy the requirements above the write will fail.</p>
<p><i>Other PNG metadata tags</i></p>
<ul> <li> <br/> &quot;png_interlace&quot;, &quot;png_interlace_name&quot; - only set when reading, &quot;png_interlace&quot; is set to the type of interlacing used by the file, 0 for one, 1 for Adam7. &quot;png_interlace_name&quot; is set to a keyword describing the interlacing, either &quot;none&quot; or &quot;adam7&quot;.</li> <li> <br/> &quot;png_srgb_intent&quot; - the sRGB rendering intent for the image. an integer from 0 to 3, per the PNG specification. If this chunk is found in the PNG file the &quot;gAMA&quot; and &quot;cHRM&quot; are ignored and the &quot;png_gamma&quot; and &quot;png_chroma_...&quot; tags are not set. Similarly when writing if &quot;png_srgb_intent&quot; is set the &quot;gAMA&quot; and &quot;cHRM&quot; chunks are not written.</li> <li> <br/> &quot;png_gamma&quot; - the gamma of the image. This value is not currently used by Imager when processing the image, but this may change in the future.</li> <li> <br/> &quot;png_chroma_white_x&quot;, &quot;png_chroma_white_y&quot;, &quot;png_chroma_red_x&quot;, &quot;png_chroma_red_y&quot;, &quot;png_chroma_green_x&quot;, &quot;png_chroma_green_y&quot;, &quot;png_chroma_blue_x&quot;, &quot;png_chroma_blue_y&quot; - the primary chromaticities of the image, defining the color model. This is currently not used by Imager when processing the image, but this may change in the future.</li> <li>&quot;i_xres&quot;, &quot;i_yres&quot;, &quot;i_aspect_only&quot; - processed per <i>Imager::ImageTypes/CommonTags</i>.</li> <li> <br/> &quot;png_bits&quot; - the number of bits per sample in the representation. Ignored when writing.</li> <li> <br/> &quot;png_time&quot; - the creation time of the file formatted as &quot;<i>year</i>-<i>month</i>-<i>day</i>T<i>hour</i>:<i>minute</i>:<i>second</i>&quot;. This is stored as time data structure in the file, not a string. If you set &quot;png_time&quot; and it cannot be parsed as above, writing the PNG file will fail.</li> <li>&quot;i_background&quot; - set from the &quot;sBKG&quot; when reading an image file.</li>
</ul>
<p> <br/> You can control the level of <i>zlib</i> compression used when writing with the &quot;png_compression_level&quot; parameter. This can be an integer between 0 (uncompressed) and 9 (best compression).</p>
<p> <br/> If you're using <i>libpng</i> 1.6 or later, or an earlier release configured with &quot;PNG_BENIGN_ERRORS_SUPPORTED&quot;, you can choose to ignore file format errors the authors of <i>libpng</i> consider <i>benign</i>, this includes at least CRC errors and palette index overflows. Do this by supplying a true value for the &quot;png_ignore_benign_errors&quot; parameter to the <b>read()</b> method:</p>

<pre>  $im-&gt;read(file =&gt; &quot;foo.png&quot;, png_ignore_benign_errors =&gt; 1)
    or die $im-&gt;errstr;
</pre> <h3>ICO (Microsoft Windows Icon) and CUR (Microsoft Windows Cursor)</h3>
<p>Icon and Cursor files are very similar, the only differences being a number in the header and the storage of the cursor hot spot. I've treated them separately so that you're not messing with tags to distinguish between them.</p>
<p>The following tags are set when reading an icon image and are used when writing it:</p>
<dl> 
<dt>ico_mask</dt> 
<dd>This is the AND mask of the icon. When used as an icon in Windows 1 bits in the mask correspond to pixels that are modified by the source image rather than simply replaced by the source image. <p>Rather than requiring a binary bitmap this is accepted in a specific format:</p> </dd>
</dl> <ul> <li>first line consisting of the 0 placeholder, the 1 placeholder and a newline.</li> <li>following lines which contain 0 and 1 placeholders for each scan line of the image, starting from the top of the image.</li>
</ul> <p>When reading an image, '.' is used as the 0 placeholder and '*' as the 1 placeholder. An example:</p>

<pre>  .*
  ..........................******
  ..........................******
  ..........................******
  ..........................******
  ...........................*****
  ............................****
  ............................****
  .............................***
  .............................***
  .............................***
  .............................***
  ..............................**
  ..............................**
  ...............................*
  ...............................*
  ................................
  ................................
  ................................
  ................................
  ................................
  ................................
  *...............................
  **..............................
  **..............................
  ***.............................
  ***.............................
  ****............................
  ****............................
  *****...........................
  *****...........................
  *****...........................
  *****...........................
</pre> <p>The following tags are set when reading an icon:</p>
<dl> 
<dt>ico_bits</dt> 
<dd>The number of bits per pixel used to store the image.</dd>
</dl>
<p>For cursor files the following tags are set and read when reading and writing:</p>
<dl> 
<dt>cur_mask</dt> 
<dd>This is the same as the ico_mask above.</dd> 
<dt>cur_hotspotx</dt> 
 
<dt>cur_hotspoty</dt> 
<dd>The &quot;hot&quot; spot of the cursor image. This is the spot on the cursor that you click with. If you set these to out of range values they are clipped to the size of the image when written to the file.</dd>
</dl>
<p>The following parameters can be supplied to <b>read()</b> or <b>read_multi()</b> to control reading of ICO/CUR files:</p>
<ul> <li>&quot;ico_masked&quot; - if true, the default, then the icon/cursors mask is applied as an alpha channel to the image, unless that image already has an alpha channel. This may result in a paletted image being returned as a direct color image. Default: 1  <pre>  # retrieve the image as stored, without using the mask as an alpha
  # channel
  $img-&gt;read(file =&gt; 'foo.ico', ico_masked =&gt; 0)
    or die $img-&gt;errstr;
    </pre> <p>This was introduced in Imager 0.60. Previously reading ICO images acted as if &quot;ico_masked =&gt; 0&quot;.</p> </li> <li>&quot;ico_alpha_masked&quot; - if true, then the icon/cursor mask is applied as an alpha channel to images that already have an alpha mask. Note that this will only make pixels transparent, not opaque. Default: 0. <p>Note: If you get different results between &quot;ico_alpha_masked&quot; being set to 0 and 1, your mask may break when used with the Win32 API.</p> </li>
</ul>
<p>&quot;cur_bits&quot; is set when reading a cursor.</p>
<p>Examples:</p>

<pre>  my $img = Imager-&gt;new(xsize =&gt; 32, ysize =&gt; 32, channels =&gt; 4);
  $im-&gt;box(color =&gt; 'FF0000');
  $im-&gt;write(file =&gt; 'box.ico');
  $im-&gt;settag(name =&gt; 'cur_hotspotx', value =&gt; 16);
  $im-&gt;settag(name =&gt; 'cur_hotspoty', value =&gt; 16);
  $im-&gt;write(file =&gt; 'box.cur');
</pre> <h3>SGI (RGB, BW)</h3>
<p>SGI images, often called by the extensions, RGB or BW, can be stored either uncompressed or compressed using an RLE compression.</p>
<p>By default, when saving to an extension of &quot;rgb&quot;, &quot;bw&quot;, &quot;sgi&quot;, &quot;rgba&quot; the file will be saved in SGI format. The file extension is otherwise ignored, so saving a 3-channel image to a &quot;.bw&quot; file will result in a 3-channel image on disk.</p>
<p>The following tags are set when reading a SGI image:</p>
<ul> <li>i_comment - the &quot;IMAGENAME&quot; field from the image. Also written to the file when writing.</li> <li>sgi_pixmin, sgi_pixmax - the &quot;PIXMIN&quot; and &quot;PIXMAX&quot; fields from the image. On reading image data is expanded from this range to the full range of samples in the image.</li> <li>sgi_bpc - the number of bytes per sample for the image. Ignored when writing.</li> <li>sgi_rle - whether or not the image is compressed. If this is non-zero when writing the image will be compressed.</li>
</ul> <h2>ADDING NEW FORMATS</h2>
<p>To support a new format for reading, call the <b>register_reader()</b> class method:</p>
<dl> 
<dt><b>register_reader()</b></dt> 
<dd>Registers single or multiple image read functions. <p>Parameters:</p> </dd>
</dl> <ul> <li>type - the identifier of the file format, if Imager's <b>i_test_format_probe()</b> can identify the format then this value should match <b>i_test_format_probe()</b>'s result. <p>This parameter is required.</p> </li> <li>single - a code ref to read a single image from a file. This is supplied:</li>
</ul> <ul> <li>the object that <b>read()</b> was called on,</li> <li>an Imager::IO object that should be used to read the file, and</li> <li>all the parameters supplied to the <b>read()</b> method.</li>
</ul> <p>The single parameter is required.</p> <dl> 
<dt>•</dt> 
<dd>multiple - a code ref which is called to read multiple images from a file. This is supplied:</dd>
</dl> <ul> <li>an Imager::IO object that should be used to read the file, and</li> <li>all the parameters supplied to the <b>read_multi()</b> method.</li>
</ul>  <p>Example:</p>

<pre>  # from Imager::File::ICO
  Imager-&gt;register_reader
    (
     type=&gt;'ico',
     single =&gt; 
     sub { 
       my ($im, $io, %hsh) = @_;
       $im-&gt;{IMG} = i_readico_single($io, $hsh{page} || 0);
       unless ($im-&gt;{IMG}) {
         $im-&gt;_set_error(Imager-&gt;_error_as_msg);
         return;
       }
       return $im;
     },
     multiple =&gt;
     sub {
       my ($io, %hsh) = @_;
     
       my @imgs = i_readico_multi($io);
       unless (@imgs) {
         Imager-&gt;_set_error(Imager-&gt;_error_as_msg);
         return;
       }
       return map { 
         bless { IMG =&gt; $_, DEBUG =&gt; $Imager::DEBUG, ERRSTR =&gt; undef }, 'Imager'
       } @imgs;
     },
    );
</pre> <dl> 
<dt><b>register_writer()</b></dt> 
<dd>Registers single or multiple image write functions. <p>Parameters:</p> </dd>
</dl> <ul> <li>type - the identifier of the file format. This is typically the extension in lowercase. <p>This parameter is required.</p> </li> <li>single - a code ref to write a single image to a file. This is supplied:</li>
</ul> <ul> <li>the object that <b>write()</b> was called on,</li> <li>an Imager::IO object that should be used to write the file, and</li> <li>all the parameters supplied to the <b>write()</b> method.</li>
</ul> <p>The single parameter is required.</p> <dl> 
<dt>•</dt> 
<dd>multiple - a code ref which is called to write multiple images to a file. This is supplied:</dd>
</dl> <ul> <li>the class name <b>write_multi()</b> was called on, this is typically &quot;Imager&quot;.</li> <li>an Imager::IO object that should be used to write the file, and</li> <li>all the parameters supplied to the <b>read_multi()</b> method.</li>
</ul>  
<dl> 
<dt>add_type_extensions($type, $ext, ...)</dt> 
<dd>This class method can be used to add extensions to the map used by &quot;def_guess_type&quot; when working out the file type a filename extension.  <pre>  Imager-&gt;add_type_extension(mytype =&gt; &quot;mytype&quot;, &quot;mytypish&quot;);
  ...
  $im-&gt;write(file =&gt; &quot;foo.mytypish&quot;) # use the mytype handler
    </pre> </dd>
</dl>
<p>If you name the reader module &quot;Imager::File::&quot;<i>your-format-name</i> where <i>your-format-name</i> is a fully upper case version of the type value you would pass to <b>read()</b>, <b>read_multi()</b>, <b>write()</b> or <b>write_multi()</b> then Imager will attempt to load that module if it has no other way to read or write that format.</p>
<p>For example, if you create a module Imager::File::GIF and the user has built Imager without it's normal GIF support then an attempt to read a GIF image will attempt to load Imager::File::GIF.</p>
<p>If your module can only handle reading then you can name your module &quot;Imager::File::&quot;<i>your-format-name</i>&quot;Reader&quot; and Imager will attempt to autoload it.</p>
<p>If your module can only handle writing then you can name your module &quot;Imager::File::&quot;<i>your-format-name</i>&quot;Writer&quot; and Imager will attempt to autoload it.</p> <h2>PRELOADING FILE MODULES</h2>
<dl> 
<dt><b>preload()</b></dt> 
<dd>&quot;Imager-&gt;preload&quot; preloads the file support modules included with or that have been included with Imager in the past. <p>It isn't typically needed, but some cases where you might want to use it:</p> </dd>
</dl> <ul> <li>For use in forking servers such as mod_perl to allow as many pages as possible to be shared between parent and child processes.</li> <li>to avoid runtime loading of a module from delaying output in an animation.</li> <li>if you're loading modules from a relative $ENV{PERL5LIB} and expect to change directories.</li>
</ul> <p>You probably don't need it.</p>
<p>If the module is not available no error occurs.</p>
<p>Preserves $@.</p>

<pre>  use Imager;
  Imager-&gt;preload;
</pre> <h2>EXAMPLES</h2> <h3>Producing an image from a CGI script</h3>
<p>Once you have an image the basic mechanism is:</p>
<dl> 
<dt>1.</dt> 
<dd>set STDOUT to autoflush</dd> 
<dt>2.</dt> 
<dd>output a content-type header, and optionally a content-length header</dd> 
<dt>3.</dt> 
<dd>put STDOUT into binmode</dd> 
<dt>4.</dt> 
<dd>call <b>write()</b> with the &quot;fd&quot; or &quot;fh&quot; parameter. You will need to provide the &quot;type&quot; parameter since Imager can't use the extension to guess the file format you want.</dd>
</dl>

<pre>  # write an image from a CGI script
  # using CGI.pm
  use CGI qw(:standard);
  $| = 1;
  binmode STDOUT;
  print header(-type=&gt;'image/gif');
  $img-&gt;write(type=&gt;'gif', fd=&gt;fileno(STDOUT))
    or die $img-&gt;errstr;
</pre>
<p>If you want to send a content length you can send the output to a scalar to get the length:</p>

<pre>  my $data;
  $img-&gt;write(type=&gt;'gif', data=&gt;\$data)
    or die $img-&gt;errstr;
  binmode STDOUT;
  print header(-type=&gt;'image/gif', -content_length=&gt;length($data));
  print $data;
</pre> <h3>Writing an animated GIF</h3>
<p>The basic idea is simple, just use <b>write_multi()</b>:</p>

<pre>  my @imgs = ...;
  Imager-&gt;write_multi({ file=&gt;$filename, type=&gt;'gif' }, @imgs);
</pre>
<p>If your images are RGB images the default quantization mechanism will produce a very good result, but can take a long time to execute. You could either use the standard web color map:</p>

<pre>  Imager-&gt;write_multi({ file=&gt;$filename, 
                        type=&gt;'gif',
                        make_colors=&gt;'webmap' },
                      @imgs);
</pre>
<p>or use a median cut algorithm to built a fairly optimal color map:</p>

<pre>  Imager-&gt;write_multi({ file=&gt;$filename,
                        type=&gt;'gif',
                        make_colors=&gt;'mediancut' },
                      @imgs);
</pre>
<p>By default all of the images will use the same global color map, which will produce a smaller image. If your images have significant color differences, you may want to generate a new palette for each image:</p>

<pre>  Imager-&gt;write_multi({ file=&gt;$filename,
                        type=&gt;'gif',
                        make_colors=&gt;'mediancut',
                        gif_local_map =&gt; 1 },
                      @imgs);
</pre>
<p>which will set the &quot;gif_local_map&quot; tag in each image to 1. Alternatively, if you know only some images have different colors, you can set the tag just for those images:</p>

<pre>  $imgs[2]-&gt;settag(name=&gt;'gif_local_map', value=&gt;1);
  $imgs[4]-&gt;settag(name=&gt;'gif_local_map', value=&gt;1);
</pre>
<p>and call <b>write_multi()</b> without a &quot;gif_local_map&quot; parameter, or supply an arrayref of values for the tag:</p>

<pre>  Imager-&gt;write_multi({ file=&gt;$filename,
                        type=&gt;'gif',
                        make_colors=&gt;'mediancut',
                        gif_local_map =&gt; [ 0, 0, 1, 0, 1 ] },
                      @imgs);
</pre>
<p>Other useful parameters include &quot;gif_delay&quot; to control the delay between frames and &quot;transp&quot; to control transparency.</p> <h3>Reading tags after reading an image</h3>
<p>This is pretty simple:</p>

<pre>  # print the author of a TIFF, if any
  my $img = Imager-&gt;new;
  $img-&gt;read(file=&gt;$filename, type='tiff') or die $img-&gt;errstr;
  my $author = $img-&gt;tags(name=&gt;'tiff_author');
  if (defined $author) {
    print &quot;Author: $author\n&quot;;
  }
</pre> <h2>BUGS</h2>
<p>When saving GIF images the program does NOT try to shave off extra colors if it is possible. If you specify 128 colors and there are only 2 colors used - it will have a 128 color table anyway.</p> <h2>SEE ALSO</h2>
<p><b>Imager</b>(3)</p> <h2>AUTHOR</h2>
<p>Tony Cook &lt;tonyc@cpan.org&gt;, Arnar M. Hrafnkelsson</p>
