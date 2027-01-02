---
title: "Image::PNG::Libpng(3)"
name: "image-png-libpng"
section: "3"
letter: "i"
url: "/docs/linux/man/3-image-png-libpng/"
description: "Image::PNG::Libpng – Perl interface to the C library \"libpng\"."
---

<p>Image::PNG::Libpng – Perl interface to the C library &quot;libpng&quot;.</p> <h2>SYNOPSIS</h2>
<p>Libpng-like interface:</p><pre><code>    use Image::PNG::Libpng ':all';
    my $png = create_read_struct ();
    open my $file, '&lt;:raw', 'nice.png' or die $!;
    $png-&gt;init_io ($file);
    $png-&gt;read_png ();
    close $file;
    # Get all valid chunks
    my $valid = $png-&gt;get_valid ();
    my @valid_chunks = sort grep {$valid-&gt;{$_}} keys %$valid;
    print "Valid chunks are ", join (", ", @valid_chunks), "\n";
    # Print image information
    my $header = $png-&gt;get_IHDR ();
    for my $k (keys %$header) {
        print "$k: $header-&gt;{$k}\n";
    }
(This example is included as examples/synopsis.pl &lt;https://fastapi.metacpan.org/source/BKB/Image-PNG-Libpng-0.60/examples/synopsis.pl&gt; in the distribution.)</code></pre><p>Simple interface:</p><pre><code>    use Image::PNG::Libpng ':all';
    my $png = read_png_file ('../t/tantei-san.png');
    # Get all valid chunks
    my $valid = $png-&gt;get_valid ();
    my @valid_chunks = sort grep {$valid-&gt;{$_}} keys %$valid;
    print "Valid chunks are ", join (", ", @valid_chunks), "\n";
    # Print image information
    my $header = $png-&gt;get_IHDR ();
    for my $k (keys %$header) {
        if ($k eq 'color_type') {
            print "$k: " . color_type_name ($header-&gt;{$k}) . "\n";
        }
        else {
            print "$k: $header-&gt;{$k}\n";
        }
    }
    my $wpng = $png-&gt;copy_png ();
    $wpng-&gt;write_png_file ('new.png');
(This example is included as examples/synopsis-easy.pl &lt;https://fastapi.metacpan.org/source/BKB/Image-PNG-Libpng-0.60/examples/synopsis-easy.pl&gt; in the distribution.)</code></pre><h2>VERSION</h2>
<p>This document describes Image::PNG::Libpng version 0.60, corresponding to git commit c8b9220ff9731ddfc6ff4b0d5f7bfed775d952fe &lt;https://github.com/benkasminbullock/image-png-libpng/commit/c8b9220ff9731ddfc6ff4b0d5f7bfed775d952fe&gt; at Tue Mar 17 11:06:31 2026 +0900.</p>
<p>Unless otherwise qualified, comments in this document on the libpng source code and documentation refer to libpng version 1.6.45. Libpng is not bundled with this distribution, so your installed version may vary.</p> <h2>DESCRIPTION</h2>
<p>Image::PNG::Libpng is a Perl library for accessing the contents of PNG (Portable Network Graphics) images. Image::PNG::Libpng enables Perl to use the &quot;libpng&quot; library to read and write files in PNG format. Image::PNG::Libpng does not contain the libpng library. The libpng library must be installed on your computer prior to installing Image::PNG::Libpng.</p>
<p>Image::PNG::Libpng consists of Perl subroutines which mirror the C functions in libpng, plus helper subroutines to make it easier to read and write PNG data in Perl.</p>
<p>For those familiar with libpng, the section &quot;Differences from libpng&quot; explains the differences with libpng.</p> <h2>FUNCTIONS</h2>
<p>The functions in the module are gathered into the following categories: &quot;Simple input and output&quot;, which describes some convenience functions, &quot;Libpng-style input and output&quot;, which describes functions which closely mirror libpng, &quot;The image header&quot;, which describes functions for reading and writing the meta-information about PNG images, &quot;Image data&quot;, which describes functions for accessing the image data itself, &quot;Text chunks&quot;, &quot;Private chunks&quot;, &quot;Library version functions&quot;, &quot;Compression and filtering&quot;, &quot;Other chunks&quot;, &quot;Libpng transformations&quot;, &quot;Other libpng functions&quot;, functions from libpng which don't fit elsewhere, and &quot;Other functions&quot;, which are functions specific to this module.</p> <h2>Simple input and output</h2>
<p>These convenience functions combine common operations. They are not part of the original libpng API.</p> <h3>copy_png</h3>
<pre>    my $outpng = $png-&gt;copy_png ();
</pre>
<p>Copy a PNG from a read to a write structure. This function bridges two kinds of object, &quot;read a png&quot; objects created by &quot;create_read_struct&quot; and &quot;write a png&quot; objects created by &quot;create_write_struct&quot;. This function copies all the valid chunks from a read structure to a write structure.</p>
<p>The following example demonstrates copying a PNG.</p>

<pre>    use utf8;
    use FindBin '$Bin';
    use Image::PNG::Libpng qw(read_png_file write_png_file) ;
    my $pngin = read_png_file (&quot;$Bin/../t/tantei-san.png&quot;);
    my $pngout = $pngin-&gt;copy_png ();
    $pngout-&gt;set_text ([{key =&gt; 'Name', text =&gt; 'Shunsaku Kudo'}]); 
    # $pngout-&gt;write_png_file ('copy.png');
</pre>
<p>(This example is included as <i>examples/copy-png.pl</i> &lt;https://fastapi.metacpan.org/source/BKB/Image-PNG-Libpng-0.60/examples/copy-png.pl&gt; in the distribution.)</p> <h3>create_reader</h3>
<pre>     my $png = create_reader ('file.png');
     $png-&gt;read_png ();
</pre>
<p>This combines &quot;create_read_struct&quot;, &quot;open&quot;, and &quot;init_io&quot; on the specified file name but does not read the file in. This is for the case that the user wants to apply some kind of transformation.</p>
<p><i>Setting the background</i></p>
<p>In the following example, the user sets the background with &quot;set_background&quot; to replace the alpha channel.</p>

<pre>    use utf8;
    use FindBin '$Bin';
    use Image::PNG::Libpng ':all';
    use Image::PNG::Const ':all';
    my $file = &quot;$Bin/luv.png&quot;;
    my %color = (red =&gt; 0xC0, green =&gt; 0xFF, blue =&gt; 0xFF);
    my $png = create_reader ($file);
    $png-&gt;set_background (\%color, PNG_BACKGROUND_GAMMA_SCREEN, 0);
    $png-&gt;read_png ();
    my $wpng = copy_png ($png);
    $wpng-&gt;write_png_file (&quot;$Bin/set-background.png&quot;);
</pre>
<p>(This example is included as <i>examples/set-background.pl</i> &lt;https://fastapi.metacpan.org/source/BKB/Image-PNG-Libpng-0.60/examples/set-background.pl&gt; in the distribution.)</p>
<p>examples/luv.png &lt;https://fastapi.metacpan.org/source/BKB/Image-PNG-Libpng-0.60/examples/luv.png&gt; is included in the distribution.</p>
<p>examples/set-background.png &lt;https://fastapi.metacpan.org/source/BKB/Image-PNG-Libpng-0.60/examples/set-background.png&gt; is included in the distribution.</p>
<p>This function was added to the module in version 0.53.</p> <h3>create_writer</h3>
<pre>     my $png = create_writer ('file.png');
     $png-&gt;set_IHDR (\%ihdr);
     $png-&gt;set_rows (\@rows);
     $png-&gt;write_png ();
</pre>
<p>This combines &quot;create_write_struct&quot;, &quot;open&quot;, and &quot;init_io&quot; on the specified file name but does not read the file in. This is for the case that the user wants to apply some kind of transformation before writing.</p>
<p>This function was added to the module in version 0.53.</p> <h3>read_from_scalar</h3>
<pre>     my $png = read_from_scalar ($string);
</pre>
<p>This creates an image structure $png from the contents of a Perl scalar variable $string containing PNG image data, for example data read from a file, or data obtained from a web page. The first argument, $png, is a PNG structure created with &quot;create_read_struct&quot;. It reads in all the data from the structure on being called.</p>
<p>This is useful when image data is stored in a Perl scalar. For example</p>

<pre>    use Image::PNG::Libpng 'read_from_scalar';
    use LWP::Simple;
    use JSON::Create;
    my $image_data = get 'http://libpng.org/pub/png/img_png/libpng-88x31.png';
    # Now $image_data contains the PNG file
    my $png = read_from_scalar ($image_data);
    # Now $png contains the PNG information from the image.
    # Get the header.
    my $header = $png-&gt;get_IHDR ();
    my $jc = JSON::Create-&gt;new (indent =&gt; 1, sort =&gt; 1);
    print $jc-&gt;run ($header);
</pre>
<p>(This example is included as <i>examples/get-www-png.pl</i> &lt;https://fastapi.metacpan.org/source/BKB/Image-PNG-Libpng-0.60/examples/get-www-png.pl&gt; in the distribution.)</p>
<p>The output looks like this:</p>

<pre>    {
            &quot;bit_depth&quot;:4,
            &quot;color_type&quot;:3,
            &quot;height&quot;:31,
            &quot;interlace_method&quot;:0,
            &quot;width&quot;:88
    }
</pre>
<p>See also &quot;Input and output manipulation functions&quot;.</p> <h3>read_png_file</h3>
<pre>     my $png = read_png_file ('q.png');
</pre>
<p>Open <i>q.png</i> and read its contents into $png.</p>
<p>This combines &quot;create_read_struct&quot;, &quot;open&quot;, &quot;init_io&quot;, and &quot;read_png&quot;. The return value is the same as that of &quot;create_read_struct&quot; with the entire PNG image already read in.</p>
<p>The optional argument to &quot;read_png&quot; can be specified using an optional &quot;transforms&quot; argument:</p>

<pre>    my $png = read_png_file ('file.png', transforms =&gt; PNG_TRANSFORM_EXPAND);
</pre>
<p>&quot;croak&quot; in Carp is used to signal errors opening or closing the file.</p> <h3>set_transforms</h3>
<pre>    $png-&gt;set_transforms (PNG_TRANSFORM_BGR);
</pre>
<p>Set transforms for reading and writing. This is the same as the optional argument to &quot;read_png&quot; or &quot;write_png&quot;. If both this and the optional argument are given, the optional argument overrides what is set here.</p> <h3>write_png_file</h3>
<pre>    $png-&gt;write_png_file ('nice.png');
</pre>
<p>This combines open, &quot;init_io&quot;, and &quot;write_png&quot; to write an entire PNG image out to the file name specified by the argument. $png must be the object created by &quot;create_write_struct&quot;, so &quot;read_png_file&quot; followed by a call to this does not work. See &quot;copy_png&quot; if you need to do that kind of operation.</p>
<p>The optional argument to &quot;write_png&quot; can be specified using &quot;set_transforms&quot;.</p>
<p>&quot;croak&quot; in Carp is used to signal errors opening or closing the file.</p> <h3>write_to_scalar</h3>
<pre>    my $image_data = $png-&gt;write_to_scalar ();
</pre>
<p>This writes the PNG image data in $png into a Perl scalar. The first argument, $png, is a writeable PNG structure created with &quot;create_write_struct&quot;. The return value of the subroutine is the Perl scalar containing the image data.</p>
<p>So, for example,</p>

<pre>    # This CGI script prints a PNG in a random colour.
    
    use Image::PNG::Libpng ':all';
    use Image::PNG::Const ':all';
    my $png = create_write_struct ();
    my $size = 100;
    $png-&gt;set_IHDR ({height =&gt; $size, width =&gt; $size, bit_depth =&gt; 8,
                     color_type =&gt; PNG_COLOR_TYPE_RGB});
    my $bytes = pack &quot;CCC&quot;, randcol (), randcol (), randcol ();
    my @rows = ($bytes x $size) x $size;
    $png-&gt;set_rows (\@rows);
    my $img = $png-&gt;write_to_scalar ();
    binmode STDOUT;
    print &quot;Content-Type:image/png\r\n\r\n$img&quot;;
    exit;
    sub randcol
    {
        return int (rand () * 0x100);
    }
</pre>
<p>(This example is included as <i>examples/png-cgi.pl</i> &lt;https://fastapi.metacpan.org/source/BKB/Image-PNG-Libpng-0.60/examples/png-cgi.pl&gt; in the distribution.)</p>
<p>See also &quot;Input and output manipulation functions&quot;.</p>
<p>The optional argument to &quot;write_png&quot; can be specified using &quot;set_transforms&quot;.</p> <h2>Libpng-style input and output</h2>
<p>There are two different &quot;new&quot;-like functions, depending on whether you want to read or write a PNG, &quot;create_read_struct&quot; and &quot;create_write_struct&quot;. These are based on the libpng API. Input uses &quot;open&quot; plus &quot;init_io&quot; followed by &quot;read_png&quot; or &quot;write_png&quot;.</p> <h3>Examples</h3>
<p><i>A self-pixellating program</i></p>
<p>This example demonstrates writing a monochrome PNG by creating a write structure with &quot;create_write_struct&quot;, opening a filehandle to write it, associating the filehandle with the PNG structure with &quot;init_io&quot;, then using the functions &quot;write_info&quot;, &quot;write_image&quot;, and then &quot;write_end&quot; to actually write the PNG data to the file.</p>

<pre>    use utf8;
    use FindBin '$Bin';
    use Image::PNG::Libpng ':all';
    use Image::PNG::Const ':all';
    my $outfile = &quot;$Bin/mono.png&quot;;
    my ($height, $width, $rows) = pixelate (__FILE__, 5);
    my $png = create_write_struct ();
    open my $out, &quot;&gt;:raw&quot;, $outfile or die $!;
    $png-&gt;init_io ($out);
    $png-&gt;set_IHDR ({height =&gt; $height, width =&gt; $width, bit_depth =&gt; 1,
                     color_type =&gt; PNG_COLOR_TYPE_GRAY});
    $png-&gt;set_text ([{key =&gt; 'silly', text =&gt; 'finely-tuned breakfast cereal',}]);
    $png-&gt;set_tIME ({year =&gt; 1999});
    $png-&gt;write_info ();
    $png-&gt;set_invert_mono ();
    # PNG puts the leftmost pixel in the high-order part of the byte.
    $png-&gt;set_packswap ();
    $png-&gt;write_image ($rows);
    $png-&gt;write_end ();
    close $out or die $!;
    exit;
    
    sub pixelate
    {
        my ($file, $box) = @_;
        open my $in, &quot;&lt;&quot;, $file or die &quot;Can't open '$file': $!&quot;;
        my $width = 0;
        my @lines;
        while (&lt;$in&gt;) {
            chomp;
            s/\t/        /g;
            push @lines, $_;
            if (length ($_) &gt; $width) {
                $width = length ($_);
            }
        }
        close $in or die $!;
        $width *= $box;
        my $height = scalar (@lines) * $box;
        my $zero = pack &quot;C&quot;, 0;
        my $bwidth = int(($width+7)/8);
        my @rows = ($zero x $bwidth) x $height;
        for my $r (0..$height-1) {
            my $y = int ($r/$box);
            my $line = $lines[$y];
            for my $x (0..length ($line) - 1) {
                if (substr ($line, $x, 1) ne ' ') {
                    for my $c (0..$box - 1) {
                        my $offset = $x*$box + $c;
                        my $byte = int ($offset / 8);
                        my $bit = $offset % 8;
                        my $octet = ord (substr ($rows[$r], $byte, 1));
                        substr ($rows[$r], $byte, 1) = chr ($octet | 1&lt;&lt;$bit);
                    }
                }
            }
        }
        return ($height, $width, \@rows);
    }
</pre>
<p>(This example is included as <i>examples/libpng-write.pl</i> &lt;https://fastapi.metacpan.org/source/BKB/Image-PNG-Libpng-0.60/examples/libpng-write.pl&gt; in the distribution.)</p>
<p>examples/mono.png &lt;https://fastapi.metacpan.org/source/BKB/Image-PNG-Libpng-0.60/examples/mono.png&gt; is included in the distribution.</p> <h3>create_read_struct</h3>
<pre>     my $png = create_read_struct ();
</pre>
<p>Create a structure for reading a PNG. The return value can be used as an object with the other functions as methods. It can be copied to a write structure with &quot;copy_png&quot;.</p>
<p>This function corresponds to &quot;png_create_read_struct&quot; in libpng plus &quot;create_info_struct&quot; (see &quot;No info structure&quot;) with the error and warning handler variables set up to use Perl's error reporting.</p> <h3>create_write_struct</h3>
<pre>     my $png = create_write_struct ();
</pre>
<p>Create a structure for writing a PNG. This can be used as an object with the other functions as methods.</p>
<p>This function corresponds to &quot;png_create_write_struct&quot; in libpng plus &quot;create_info_struct&quot; (see &quot;No info structure&quot;) with the error and warning handler variables set up to use Perl's error reporting.</p> <h3>init_io</h3>
<pre>     open my $file, &quot;&lt;&quot;, 'nice.png';
     $png-&gt;init_io ($file);
</pre>
<p>Set the file which $png reads or writes to $file. $file must be an already-opened Perl file handle. If $png was created with &quot;create_write_struct&quot;, $file must be opened for writing. If $png was created with &quot;create_read_struct&quot;, $file must be open for reading.</p>
<p>Since PNG files are binary files, it is safest to specify the &quot;raw&quot; pragma or use &quot;binmode&quot; with the file to override any default text file encoding which Perl might be using:</p>

<pre>     open my $file, &quot;&gt;:raw&quot;, 'output.png';
</pre>
<p>or</p>

<pre>     open my $file, &quot;&gt;&quot;, 'output.png';
     binmode $file;
</pre>
<p>This function corresponds to &quot;png_init_io&quot; in libpng, with a Perl file handle substituting for the C &quot;FILE *&quot;.</p>
<p><i>Caveats when using init_io</i></p>
<p>Check the return value of open</p>
<p>On some versions of Perl, &quot;init_io&quot; may crash in some circumstances with an error like &quot;segmentation fault&quot;, if you use code like</p>

<pre>    my $png = create_read_struct ();
    open my $file, &quot;&lt;:raw&quot;, &quot;some.png&quot;;
    $png-&gt;init_io ($file);
</pre>
<p>and you do not check whether the call to &quot;open&quot; was successful, and <i>some.png</i> does not exist. The crash occurs within Perl's conversion of $file into a C &quot;FILE *&quot; pointer, before this module's code runs. This bug was fixed in Perls after version 5.24.1. To avoid trouble, please check the return value of &quot;open&quot;.</p>
<p>Cannot deal with non-file filehandles</p>
<p>Since &quot;init_io&quot; is a Perl access to an underlying C function &quot;png_init_io&quot;, it requires something which can be passed to the underlying C as a &quot;FILE *&quot;, C's file structure. If, for example you use IO::String or open a scalar reference as a file handle, since these actions do not create a C file structure, an error of the form &quot;scalar's file handle is NULL&quot; will occur.</p>
<p>If you have a PNG in the form of a Perl scalar, use &quot;read_from_scalar&quot; instead of &quot;init_io&quot;, which uses a C function called &quot;png_set_read_fn&quot; so that the C library can access the data in the Perl scalar. See also &quot;Input and output manipulation functions&quot;.</p> <h3>read_end</h3>
<pre>     $png-&gt;read_end ();
</pre>
<p>Read the part of the PNG file after the image data.</p>
<p>This function corresponds to &quot;png_read_end&quot; in libpng.</p> <h3>read_image</h3>
<pre>     my $rows = $png-&gt;read_image ();
</pre>
<p>Read the image data of the PNG file.</p>
<p>This function corresponds to &quot;png_read_image&quot; in libpng.</p> <h3>read_info</h3>
<pre>    $png-&gt;read_info ();
</pre>
<p>Read the part of the PNG file before the image data.</p>
<p>This function corresponds to &quot;png_read_info&quot; in libpng.</p> <h3>read_png</h3>
<pre>     $png-&gt;read_png ();
</pre>
<p>Read the entire PNG file into memory.</p>
<p>You can provide an argument containing transformations to apply to the image:</p>

<pre>     use Image::PNG::Const qw/PNG_TRANSFORM_STRIP_ALPHA/;
     $png-&gt;read_png (PNG_TRANSFORM_STRIP_ALPHA);
</pre>
<p>If the argument is omitted, the default value of &quot;PNG_TRANSFORM_IDENTITY&quot; (the &quot;do nothing&quot; value) is applied. The possible transformations which can be applied are</p>
<dl> 
<dt>PNG_TRANSFORM_BGR</dt> 
<dd>Flip RGB to BGR, RGBA to BGRA. See also &quot;set_bgr&quot;.</dd> 
<dt>PNG_TRANSFORM_EXPAND</dt> 
<dd>Perform <b>set_expand()</b>. See also &quot;set_expand&quot;.</dd> 
<dt>PNG_TRANSFORM_EXPAND_16</dt> 
<dd>Expand samples to 16 bits. See also &quot;set_expand_16&quot;.</dd> 
<dt>PNG_TRANSFORM_GRAY_TO_RGB</dt> 
<dd>Expand grayscale samples to RGB (or GA to RGBA). See also &quot;set_gray_to_rgb&quot;.</dd> 
<dt>PNG_TRANSFORM_IDENTITY</dt> 
<dd>No transformation.</dd> 
<dt>PNG_TRANSFORM_INVERT_ALPHA</dt> 
<dd>Change alpha from opacity to transparency. See also &quot;set_invert_alpha&quot;.</dd> 
<dt>PNG_TRANSFORM_INVERT_MONO</dt> 
<dd>Invert monochrome images. See also &quot;set_invert_mono&quot;.</dd> 
<dt>PNG_TRANSFORM_PACKING</dt> 
<dd>Expand 1, 2 and 4-bit samples to bytes. See also &quot;set_packing&quot;.</dd> 
<dt>PNG_TRANSFORM_PACKSWAP</dt> 
<dd>Change order of packed pixels to LSB first. See also &quot;set_packswap&quot;.</dd> 
<dt>PNG_TRANSFORM_SCALE_16</dt> 
<dd>Strip 16-bit samples to 8-bit accurately. See also &quot;set_scale_16&quot;.</dd> 
<dt>PNG_TRANSFORM_SHIFT</dt> 
<dd>Normalize pixels to the sBIT depth.</dd> 
<dt>PNG_TRANSFORM_STRIP_16</dt> 
<dd>Chop 16-bit samples to 8-bit less accurately. See also &quot;set_strip_16&quot;.</dd> 
<dt>PNG_TRANSFORM_STRIP_ALPHA</dt> 
<dd>Discard the alpha channel.</dd> 
<dt>PNG_TRANSFORM_SWAP_ALPHA</dt> 
<dd>Flip RGBA to ARGB or GA to AG. See also &quot;set_swap_alpha&quot;.</dd> 
<dt>PNG_TRANSFORM_SWAP_ENDIAN</dt> 
<dd>Byte-swap 16-bit samples. See also &quot;set_swap&quot;.</dd>
</dl>
<p>This function corresponds to &quot;png_read_png&quot; in libpng with a default value for the third argument. The fourth, unused, argument to &quot;png_read_png&quot; does not need to be supplied. See &quot;Unused arguments omitted&quot;.</p>
<p>It does not take a second &quot;info&quot; argument. See &quot;No info structure&quot;.</p> <h3>read_update_info</h3>
<pre>    $png-&gt;read_update_info ();
</pre>
<p>⛐🤪⚠ Inside Image::PNG::Libpng, the libpng function &quot;png_read_update_info&quot; is called before reading image data. According to &quot;The libpng documentation&quot;, this function may only be called once for any particular info structure. So although the above Perl interface exists in the module, it is strongly recommended to not use this unless you know exactly what you are doing, since it will usually cause an error when the image data is read.</p>
<p>This function corresponds to &quot;png_read_update_info&quot; in libpng</p> <h3>write_end</h3>
<pre>    $png-&gt;write_end ();
</pre>
<p>Write the final part of the PNG file.</p>
<p>This function corresponds to &quot;png_write_end&quot; in libpng.</p> <h3>write_image</h3>
<pre>    $png-&gt;write_image ($rows);
</pre>
<p>Write the image of the PNG file. $rows is an array reference as per &quot;set_rows&quot;.</p>
<p>This function corresponds to &quot;png_write_image&quot; in libpng.</p> <h3>write_info</h3>
<pre>    $png-&gt;write_info ();
</pre>
<p>Write the first part of the PNG file.</p>
<p>This function corresponds to &quot;png_write_info&quot; in libpng.</p> <h3>write_png</h3>
<pre>    $png-&gt;write_png ();
</pre>
<p>This writes the PNG to the file stream which was associated with it using &quot;init_io&quot;. For example,</p>

<pre>    open my $output, &quot;&gt;:raw&quot;, 'out.png';
    $png-&gt;init_io ($output);
    $png-&gt;write_png ();
    close $output;
</pre>
<p>An optional argument consists of transformations to apply to the PNG image before writing it:</p>

<pre>    use Image::PNG::Const qw/PNG_TRANSFORM_STRIP_ALPHA/;
    $png-&gt;write_png (PNG_TRANSFORM_STRIP_ALPHA);
</pre>
<p>The transformations which can be applied are as follows:</p>
<dl> 
<dt>PNG_TRANSFORM_BGR</dt> 
<dd>Flip RGB to BGR, RGBA to BGRA. See also &quot;set_bgr&quot;.</dd> 
<dt>PNG_TRANSFORM_INVERT_ALPHA</dt> 
<dd>Change alpha from opacity to transparency. See also &quot;set_invert_alpha&quot;.</dd> 
<dt>PNG_TRANSFORM_INVERT_MONO</dt> 
<dd>Invert monochrome images. See also &quot;set_invert_mono&quot;.</dd> 
<dt>PNG_TRANSFORM_PACKING</dt> 
<dd>Expand 1, 2 and 4-bit samples to bytes. See also &quot;set_packing&quot;.</dd> 
<dt>PNG_TRANSFORM_PACKSWAP</dt> 
<dd>Change order of packed pixels to LSB first. See also &quot;set_packswap&quot;.</dd> 
<dt>PNG_TRANSFORM_SHIFT</dt> 
<dd>Normalize pixels to the sBIT depth.</dd> 
<dt>PNG_TRANSFORM_STRIP_FILLER_AFTER</dt> 
<dd>Strip out trailing filler bytes.</dd> 
<dt>PNG_TRANSFORM_STRIP_FILLER_BEFORE</dt> 
<dd>Strip out leading filler bytes.</dd> 
<dt>PNG_TRANSFORM_SWAP_ALPHA</dt> 
<dd>Flip RGBA to ARGB or GA to AG. See also &quot;set_swap_alpha&quot;.</dd> 
<dt>PNG_TRANSFORM_SWAP_ENDIAN</dt> 
<dd>Byte-swap 16-bit samples. See also &quot;set_swap&quot;.</dd>
</dl>
<p>This function corresponds to &quot;png_write_png&quot; in libpng.</p> <h2>The image header</h2>
<p>These functions handle the header part of PNG image data. See this subsection &lt;http://www.w3.org/TR/PNG/#11IHDR&gt; of &quot;The PNG specification&quot; for information on the PNG standards for the image header.</p> <h3>color_type_name</h3>
<pre>    $name = color_type_name ($color_type);
</pre>
<p>This is a convenience function which returns a string corresponding to the numerical color type in $color_type. The name is in upper case, with words separated by underscores, as in &quot;RGB_ALPHA&quot;.</p>

<pre>    use Image::PNG::Libpng ':all';
    my $png = read_png_file ('tantei-san.png');
    my $name = color_type_name ($png-&gt;get_IHDR-&gt;{color_type});
    print &quot;Your PNG has colour type $name.\n&quot;;
</pre>
<p>(This example is included as <i>examples/color-type-name.pl</i> &lt;https://fastapi.metacpan.org/source/BKB/Image-PNG-Libpng-0.60/examples/color-type-name.pl&gt; in the distribution.)</p>
<p>This function does not correspond to anything in libpng. The names of the color types are taken from those defined in the libpng header file, &quot;png.h&quot;.</p> <h3>get_bit_depth</h3>
<pre>    my $bit_depth = $png-&gt;get_bit_depth ();
</pre>
<p>Get the bit depth, the number of bits for one channel of one pixel.</p>
<p>This function corresponds to &quot;png_get_bit_depth&quot; in libpng</p> <h3>get_channels</h3>
<pre>    my $channels = $png-&gt;get_channels ();
</pre>
<p>Get the number of channels, from one to four. The channels are the components of pixels, for example the red channel or the alpha (transparency) channel. The return value is 1 for color type &quot;PNG_COLOR_TYPE_GRAY&quot; and &quot;PNG_COLOR_TYPE_PALETTE&quot;, 2 for &quot;PNG_COLOR_TYPE_GRAY_ALPHA&quot;, 3 for &quot;PNG_COLOR_TYPE_RGB&quot; and 4 for &quot;PNG_COLOR_TYPE_RGB_ALPHA&quot; or &quot;PNG_COLOR_TYPE_RGB&quot; with a filler byte. Note that the number of channels does not necessarily correspond to the number of bytes, since the bit depth can also be 1, 2, 4, 8, or 16, depending on the color type. See also the convenience function &quot;color_type_channels&quot;.</p>
<p>This function corresponds to &quot;png_get_channels&quot; in libpng</p> <h3>get_color_type</h3>
<pre>    my $color_type = $png-&gt;get_color_type ();
</pre>
<p>This returns an integer value. If you want to get a name for the color type, use &quot;color_type_name&quot;.</p>
<p>This function corresponds to &quot;png_get_color_type&quot; in libpng.</p> <h3>get_IHDR</h3>
<pre>    my $IHDR = $png-&gt;get_IHDR ();
</pre>
<p>Read the IHDR information from the PNG file. The return value is a hash reference containing the following key/value pairs:</p>
<dl> 
<dt>width</dt> 
<dd>The width of the image in pixels.</dd> 
<dt>height</dt> 
<dd>The height of the image in pixels.</dd> 
<dt>bit_depth</dt> 
<dd>The bit depth of the image (the number of bits used for each color in a pixel). This can take the values 1, 2, 4, 8, 16.</dd> 
<dt>color_type</dt> 
<dd>The color type. This can take the values PNG_COLOR_TYPE_GRAY, PNG_COLOR_TYPE_GRAY_ALPHA, PNG_COLOR_TYPE_PALETTE, PNG_COLOR_TYPE_RGB, PNG_COLOR_TYPE_RGB_ALPHA.</dd> 
<dt>interlace_method</dt> 
<dd>The method of interlacing. This can take the values PNG_INTERLACE_NONE, PNG_INTERLACE_ADAM7.</dd>
</dl>
<p>So, for example, to get the width and height of an image,</p>

<pre>    my $ihdr = $png-&gt;get_IHDR ();
    printf &quot;Your image is %d x %d\n&quot;, $ihdr-&gt;{width}, $ihdr-&gt;{height};
</pre>
<p>This function corresponds to &quot;png_get_IHDR&quot; in libpng, with a single Perl hash reference used instead of the several pointers to integers used in libpng.</p>
<p>It does not return the fields &quot;filter_type&quot; and &quot;compression_type&quot;, since these are always 0. See &quot;Unused arguments omitted&quot;.</p> <h3>get_image_height</h3>
<pre>    my $height = $png-&gt;get_image_height ();
</pre>
<p>Get the image's height from the header.</p>
<p>This function corresponds to &quot;png_get_image_height&quot; in libpng</p> <h3>get_image_width</h3>
<pre>    my $width = $png-&gt;get_image_width ();
</pre>
<p>Get the image's width from the header.</p>
<p>This function corresponds to &quot;png_get_image_width&quot; in libpng</p> <h3>get_interlace_type</h3>
<pre>    my $interlace_type = $png-&gt;get_interlace_type ();
</pre>
<p>Get the interlace type. This is either PNG_INTERLACE_NONE or PNG_INTERLACE_ADAM7.</p>
<p>This function corresponds to &quot;png_get_interlace_type&quot; in libpng</p> <h3>get_valid</h3>
<pre>    my $valid = $png-&gt;get_valid ();
    if ($valid-&gt;{oFFs}) {
        print &quot;The PNG has valid screen offsets.\n&quot;;
    }
</pre>
<p>This function returns a hash with a key for each possible chunk which may or may not be valid. The chunks which you can test for are &quot;bKGD&quot;, &quot;cHRM&quot;, &quot;eXIf&quot;, &quot;gAMA&quot;, &quot;hIST&quot;, &quot;hIST&quot;, &quot;iCCP&quot;, IDAT, IHDR, &quot;iTXt&quot;, &quot;oFFs&quot;, &quot;pCAL&quot;, &quot;pHYs&quot;, &quot;PLTE&quot;, &quot;sBIT&quot;, &quot;sCAL&quot;, &quot;sPLT&quot;, &quot;sRGB&quot;, &quot;tEXt&quot;, &quot;tIME&quot;, &quot;tRNS&quot;, and &quot;zTXt&quot;.</p>
<p>Whereas &quot;libpng_supports&quot; tells you whether the installed libpng on your system supports various chunks, this tells you whether the chunks are present in a particular PNG image file.</p>
<p>The first argument, $png, is a PNG structure created with &quot;create_read_struct&quot;.</p>
<p>This function corresponds to &quot;png_get_valid&quot; in libpng, with the difference being that the return value is a hash containing a key for each possible chunk.</p> <h3>height</h3>
<pre>    my $height = $png-&gt;height ();
</pre>
<p>Alias for &quot;get_image_height&quot;. This is not exported, it's intended for use with the object only.</p> <h3>set_IHDR</h3>
<pre>    my $ihdr = {width =&gt; 10, height =&gt; 10, bit_depth =&gt; 8,
                color_type =&gt; PNG_COLOR_TYPE_RGB};
    $png-&gt;set_IHDR ($ihdr);
</pre>
<p>Set the IHDR chunk (the image header) of the PNG image.</p>
<p>The first argument, $png, is a writeable PNG structure created with &quot;create_write_struct&quot;. The second argument is a hash with the following values:</p>
<dl> 
<dt>width</dt> 
<dd>The width of the image in pixels. <br/> This cannot be zero, negative, or omitted.</dd> 
<dt>height</dt> 
<dd>The height of the image in pixels. <br/> This cannot be zero, negative, or omitted.</dd> 
<dt>bit_depth</dt> 
<dd>The bit depth of the image (the number of bits used for each color in a pixel). <br/> This cannot be omitted. This can have the values 1, 2, 4, 8, 16.</dd> 
<dt>color_type</dt> 
<dd>The color type. <br/> This cannot be omitted. This can have the values PNG_COLOR_TYPE_GRAY, PNG_COLOR_TYPE_GRAY_ALPHA, PNG_COLOR_TYPE_PALETTE, PNG_COLOR_TYPE_RGB, PNG_COLOR_TYPE_RGB_ALPHA.</dd> 
<dt>interlace_method</dt> 
<dd>The method of interlacing. <br/> If this is omitted, it's set to PNG_INTERLACE_NONE. This can have the values PNG_INTERLACE_NONE, PNG_INTERLACE_ADAM7.</dd>
</dl>
<p>Other fields in the hash are ignored.</p>
<p>This function corresponds to &quot;png_set_IHDR&quot; in libpng, with a single Perl hash reference used instead of the seven integers.</p>
<p>The values &quot;compression_method&quot;, &quot;filter_method&quot;, may be supplied by the user but are ignored since they may only take the value 0. See &quot;Unused arguments omitted&quot;.</p> <h3>sig_cmp</h3>
<pre>    if (sig_cmp ($should_be_png)) {
        print &quot;Your data does not have a PNG signature.\n&quot;;
    }
</pre>
<p>This subroutine looks at $should_be_png and checks whether its first bytes correspond to a valid PNG signature. It returns a true value if they do not.</p>
<p>It can also take two further arguments consisting of a byte offset and a number of bytes to check respectively:</p>

<pre>    sig_cmp ($should_be_png, 0, 8);
</pre>
<p>If these arguments are not supplied, the byte offset is assumed to be zero, and the number of bytes to check is assumed to be eight.</p>
<p>This function corresponds to &quot;png_sig_cmp&quot; in libpng, with default arguments of 0 and 8 if second and third arguments are not supplied.</p> <h3>width</h3>
<pre>    my $width = $png-&gt;width ();
</pre>
<p>Alias for &quot;get_image_width&quot;. This is not exported, it's intended for use with the object only.</p> <h2>Image data</h2>
<p>These functions deal with accessing the image data itself.</p> <h3>get_rowbytes</h3>
<pre>    my $bytes_in_a_row = $png-&gt;get_rowbytes ();
</pre>
<p>This returns the number of bytes needed to hold a transformed row of an image.</p>
<p>This function corresponds to &quot;png_get_rowbytes&quot; in libpng.</p> <h3>get_rows</h3>
<pre>    my $rows = $png-&gt;get_rows ();
    my $pixel = substr ($rows-&gt;[10], 20, 1);
</pre>
<p>This returns the rows of the PNG image, after uncompressing and unfiltering, as binary data. The return value, $rows in the example, is an array reference with a number of rows equal to the height of the PNG image. Each element of the array reference is a string containing the binary data making up a row of the image. The values of individual pixels can be extracted from using a function such as &quot;substr&quot; or &quot;unpack&quot;. This binary data is likely to contain bytes equal to zero.</p>
<p>&quot;get_rowbytes&quot; gives the number of bytes in each row.</p>
<p>Each row is a Perl string. Perl terminates each row of data with an extra zero byte at the end.</p>
<p>This function corresponds to &quot;png_get_rows&quot; in libpng.</p> <h3>set_rows</h3>
<pre>    $png-&gt;set_rows (\@rows);
</pre>
<p>Set the rows of data to be written in to the PNG to @rows. @rows needs to contain at least the same number of rows of data as the height of the PNG image set with &quot;set_IHDR&quot;, and the length of each entry needs to be at least the width of the image multiplied by the number of bytes required for each pixel.</p>
<p>This function was changed to copy the data in version 0.46.</p>
<p>This function corresponds to &quot;png_set_rows&quot; in libpng.</p> <h2>Text chunks</h2>
<p>See this subsection &lt;http://www.w3.org/TR/PNG/#11textinfo&gt; of &quot;The PNG specification&quot; for information on the PNG standards for text information.</p> <h3>get_text</h3>
<pre>    my $text_chunks = $png-&gt;get_text ();
</pre>
<p>This gets all of the text chunks in the PNG image and returns them as an array reference. Each element of the array represents one text chunk. This element is a hash reference with keys such as &quot;key&quot;, &quot;lang_key&quot;, or &quot;compression&quot; taken from the PNG's information.</p>
<p>The text data is uncompressed by libpng. If it is international text (&quot;ITXT&quot;), it is put into Perl's internal Unicode encoding if it is found to be valid UTF-8. (PNG &quot;international text&quot;, &quot;ITXT&quot; is required to be in the UTF-8 encoding, and non-international text is required to contain whitespace and printable ASCII characters only. See &quot;The PNG specification&quot; for more on the requirements of a PNG text section.)</p>
<p>This function corresponds to &quot;png_get_text&quot; in libpng, with a Perl array of hash references substituted for the C array of structs used by libpng. See &quot;set_text&quot; for details of the keys and values which may be returned.</p> <h3>set_text</h3>
<pre>    $png-&gt;set_text ([\%chunk1, \%chunk2]);
</pre>
<p>This sets the text chunks in a writeable image. The input value is an array reference containing one or more hash references. Each hash reference must have a &quot;key&quot; value for the text. According to the PNG specification, this should be between one and 79 bytes in length. This module enforces that restriction, so if you supply a key longer than that, the chunk cannot be added. A hash reference may also have the following:</p>
<dl> 
<dt>&quot;compression&quot;</dt> 
<dd>The value of &quot;compression&quot; controls the compression of the text. If &quot;compression&quot; is not supplied, a default value of PNG_TEXT_COMPRESSION_NONE is applied. The &quot;compression&quot; field can take the following values, available from Image::PNG::Const:</dd>
</dl> <dl> 
<dt>PNG_TEXT_COMPRESSION_NONE</dt> 
<dd>TEXT = Printable ASCII and space characters.</dd> 
<dt>PNG_TEXT_COMPRESSION_zTXt</dt> 
<dd>TEXT = Printable ASCII and space characters.</dd> 
<dt>PNG_ITXT_COMPRESSION_NONE</dt> 
<dd>ITXT = International text, should be UTF-8.</dd> 
<dt>PNG_ITXT_COMPRESSION_zTXt</dt> 
<dd>ITXT = International text, should be UTF-8.</dd>
</dl> 
<dl> 
<dt>&quot;itxt_length&quot;</dt> 
<dd>The string length of international text in bytes. <p>⛐🤪⚠ This is ignored by libpng when writing text chunks. When reading text chunks, if the text is marked as international text, libpng adds the length of the string in bytes in this field rather than in &quot;text_length&quot;.</p> </dd> 
<dt>&quot;lang&quot;</dt> 
<dd>This should be set to name of the language of the text, if the text chunk is iTXt. According to the PNG specification, &quot;It is an ISO 646.IRV:1991 [ISO 646] string consisting of hyphen-separated words of 1-8 alphanumeric characters each (for example cn, en-uk, no-bok, x-klingon, x-KlInGoN).&quot; <p>Support for writing &quot;lang&quot; was added in version 0.49 of this module. (Prior to that undocumented support existed via a differently-named key.)</p> <p>⛐🤪⚠ This module does not attempt to check the supplied value, but merely passes it to libpng. libpng appears not to check the value either, nor to enforce restrictions on its length.</p> </dd> 
<dt>&quot;lang_key&quot;</dt> 
<dd>This corresponds to the &quot;Translated keyword&quot; of the PNG specification. Note that the user needs to supply &quot;key&quot; and &quot;lang&quot; as well as &quot;lang_key&quot;. <p>Support for writing &quot;lang_key&quot; was added in version 0.49 of this module. (Prior to that undocumented support existed via a differently-named key.)</p> </dd> 
<dt>&quot;text&quot;</dt> 
<dd>The value of &quot;text&quot; is added to the PNG as the text segment. This can be omitted if you just want to write a key value without any accompanying text.</dd> 
<dt>&quot;text_length&quot;</dt> 
<dd>The string length in bytes. The user may set this, but it is ignored when writing PNG text chunks, instead this module uses the string length obtained from Perl. This key contains the length of the string when reading text chunks via &quot;get_text&quot;, but if the text is marked as international text, &quot;itxt_length&quot; is used to return its length in bytes, rather than this.</dd>
</dl>
<p>Whether or not the value of &quot;text&quot; is an ITXT field is decided by the value of &quot;compression&quot;.</p>
<p>People who want to fiddle with the text compression applied can do so via &quot;set_text_compression_level&quot; and the other functions described below that.</p>
<p>If &quot;set_text&quot; is called more than once, the chunks are not overwritten but appended to the existing ones. (This behaviour is from libpng itself.)</p>
<p>Prior to version 0.50, &quot;set_text&quot; would fail silently if the user added invalid chunks, for example hash references without a valid &quot;key&quot;, or things which were not hash references at all. From version 0.50, all invalid inputs cause fatal errors. However, unknown keys in the hash references do not cause fatal errors.</p>
<p>This function corresponds to &quot;png_set_text&quot; in libpng.</p>
<p><i>Example</i></p>

<pre>    use utf8;
    use Image::PNG::Const ':all';
    use Image::PNG::Libpng ':all';
    my $png = create_write_struct ();
    $png-&gt;set_IHDR ({width =&gt; 1, height =&gt; 1, bit_depth =&gt; 8,
                     color_type =&gt; PNG_COLOR_TYPE_GRAY});
    $png-&gt;set_rows (['X']);
    $png-&gt;set_text ([{
        compression =&gt; PNG_TEXT_COMPRESSION_NONE,
        key =&gt; &quot;Copyright&quot;,
        text =&gt; &quot;Copyright (C) 2020 Fat Cat&quot;,
    }, {
        compression =&gt; PNG_ITXT_COMPRESSION_zTXt,
        key =&gt; &quot;Copyright&quot;,
        lang_key =&gt; '著者権',
        lang =&gt; 'ja_JP',
        text =&gt; '©令和２年茉莉ニャンバーガーさん',
    }]);
    $png-&gt;write_png_file ('copyright.png');
</pre>
<p>(This example is included as <i>examples/set-text.pl</i> &lt;https://fastapi.metacpan.org/source/BKB/Image-PNG-Libpng-0.60/examples/set-text.pl&gt; in the distribution.)</p> <h3>text_compression_name</h3>
<pre>    my $name = Image::PNG::Libpng::text_compression_name ($text-&gt;{compression});
</pre>
<p>Given a numerical text compression type, return the equivalent name. The name is in upper case. The possible return values are</p>
<dl> 
<dt>TEXT_NONE</dt> 
 
<dt>TEXT_zTXt</dt> 
 
<dt>ITXT_NONE</dt> 
 
<dt>ITXT_zTXt</dt> 
 
<dt>an empty string</dt> 
<dd>if the compression method is unknown.</dd>
</dl>
<p>The compression field is also used to store the information about whether the text is &quot;international text&quot; in UTF-8 or not.</p>
<p>This function does not correspond to anything in libpng. The names of the text compression types are based on those in &quot;png.h&quot;, but without the word &quot;COMPRESSION&quot;, so for example the libpng constant &quot;PNG_ITXT_COMPRESSION_zTXt&quot; corresponds to a return value of &quot;ITXT_zTXt&quot;.</p> <h2>Private chunks</h2>
<p>See this subsection &lt;http://www.w3.org/TR/PNG/#12Use-of-private-chunks&gt; of &quot;The PNG specification&quot; for information on the PNG standards for private chunks.</p>
<p>To test whether your version of libpng supports &quot;private chunks&quot;, use &quot;libpng_supports&quot; with argument '&quot;UNKNOWN_CHUNKS&quot;':</p>

<pre>    if (libpng_supports ('UNKNOWN_CHUNKS')) {
        # do something
    }
</pre> <h3>get_chunk_malloc_max</h3>
<pre>    my $max = $png-&gt;get_chunk_malloc_max ();
</pre>
<p>This gets the maximum amount of memory that a chunk can use.</p>
<p>To test whether your version of libpng supports &quot;get_chunk_malloc_max&quot;, use &quot;libpng_supports&quot; with argument '&quot;CHUNK_MALLOC_MAX&quot;':</p>

<pre>    if (libpng_supports ('CHUNK_MALLOC_MAX')) {
        # do something
    }
</pre>
<p>This function corresponds to &quot;png_get_chunk_malloc_max&quot; in libpng</p> <h3>set_chunk_malloc_max</h3>
<pre>    $png-&gt;set_chunk_malloc_max ($max);
</pre>
<p>This sets the maximum amount of memory that a chunk can use. The default value of libpng 1.6.45 is 8 megabytes.</p>
<p>To test whether your version of libpng supports &quot;get_chunk_malloc_max&quot;, use &quot;libpng_supports&quot; with argument '&quot;CHUNK_MALLOC_MAX&quot;':</p>

<pre>    if (libpng_supports ('CHUNK_MALLOC_MAX')) {
        # do something
    }
</pre>
<p>This function corresponds to &quot;png_set_chunk_malloc_max&quot; in libpng</p> <h3>set_keep_unknown_chunks</h3>
<pre>    use Image::PNG::Const 'PNG_HANDLE_CHUNK_ALWAYS';
    $png-&gt;set_keep_unknown_chunks (PNG_HANDLE_CHUNK_ALWAYS);
</pre>
<p>Tell libpng not to discard unknown chunks when reading the file.</p> <h3>get_unknown_chunks</h3>
<pre>    my $private_chunks = $png-&gt;get_unknown_chunks ();
    # Get some data from a private chunk
    my $chunk_three_data = $private_chunks-&gt;[3]-&gt;{data};
    # Get the size of the data
    print length $chunk_three_data;
</pre>
<p>This gets all of the private chunks from the image. The return value is an array reference containing hash references. If there are no private chunks, this returns an undefined value. There is one element of the array for each chunk member. It is necessary to call &quot;set_keep_unknown_chunks&quot; with an appropriate value before reading the file, otherwise libpng discards unknown chunks when reading the file.</p>
<p>Each member hash reference has the following keys:</p>
<dl> 
<dt>name</dt> 
<dd>The name of the unknown chunk, in the PNG chunk format (four bytes).</dd> 
<dt>location</dt> 
<dd>The location of the unknown chunk.</dd> 
<dt>data</dt> 
<dd>The data of the unknown chunk</dd>
</dl>
<p>The &quot;size&quot; field of the PNG structure is not stored, because the &quot;data&quot; member of the hash contains information on its length.</p>
<p>This function corresponds to &quot;png_get_unknown_chunks&quot; in libpng</p> <h3>set_unknown_chunks</h3>
<pre>    $png-&gt;set_unknown_chunks (name =&gt; 'dUCk', data =&gt; 'abcdefg',
                              location =&gt; PNG_AFTER_IDAT);
</pre>
<p>⛐🤪⚠ This currently does not fully function.</p>
<p>This function corresponds to &quot;png_set_unknown_chunks&quot; in libpng</p> <h2>Library version functions</h2> <h3>access_version_number</h3>
<pre>    my $libpng_version_number = Image::PNG::Libpng::access_version_number ();
</pre>
<p>This function returns the version of the libpng library which the module is using as an integer number.</p>
<p>This function corresponds to &quot;png_access_version_number&quot; in libpng.</p> <h3>get_libpng_ver</h3>
<pre>    my $libpng_version = Image::PNG::Libpng::get_libpng_ver ();
</pre>
<p>This function returns the version of the libpng library which the module is using.</p>
<p>This function corresponds to &quot;png_get_libpng_ver&quot; in libpng. However, it doesn't require the &quot;png_structp&quot; argument of the C function. See &quot;Unused arguments omitted&quot;.</p> <h2>Compression and filtering</h2> <h3>get_compression_buffer_size</h3>
<pre>    my $size = $png-&gt;get_compression_buffer_size ();
</pre>
<p>Returns the value of the compression buffer size, which may be altered with &quot;set_compression_buffer_size&quot;.</p> <h3>set_compression_buffer_size</h3>
<pre>    $png-&gt;set_compression_buffer_size (100);
</pre>
<p>Set the size of the buffer which zlib uses to compress or decompress the image data. It takes one argument, an integer number. This cannot be less than 6.</p> <h3>set_compression_level</h3>
<pre>    $png-&gt;set_compression_level ($number);
</pre>
<p>Set the compression level used to make the PNG. A value of 0 (&quot;Z_NO_COMPRESSION&quot;) corresponds to no compression at all, otherwise $number may take values of 1 (&quot;Z_BEST_SPEED&quot;) to 9 (&quot;Z_BEST_COMPRESSION&quot;), with smaller values giving faster, and larger values giving better, that is with smaller output, compression. These correspond to the -1, -2, ... -9 options to the &quot;gzip&quot; utility, or the compression level parameter of &quot;zlib&quot;. Calling with -1 (&quot;Z_DEFAULT_COMPRESSION&quot;) reverts to the default compression. Calling with any other number outside the range 0 to 9 results in a fatal error.</p>
<p>This function was added to the module in version 0.49.</p> <h3>set_compression_mem_level</h3>
<pre>    $png-&gt;set_compression_mem_level ($argument);
</pre>
<p>⛐🤪⚠ Untested function corresponding to &quot;png_set_compression_mem_level&quot;. Takes one integer argument.</p>
<p>Sets the &quot;memLevel&quot; parameter of &quot;deflateInit2&quot; in zlib when writing PNG image data. Argument between 1 for minimum memory and 9 for maximum speed. The default is 8. See &quot;zlib documentation&quot;.</p> <h3>set_compression_window_bits</h3>
<pre>    $png-&gt;set_compression_window_bits ($argument);
</pre>
<p>⛐🤪⚠ Untested function corresponding to &quot;png_set_compression_window_bits&quot;. Takes one integer argument.</p>
<p>Sets the &quot;windowBits&quot; parameter of &quot;deflateInit2&quot; in zlib when writing PNG image data. Argument value must be between 8 and 15 for libpng. The default is 15. See the &quot;zlib documentation&quot;.</p> <h3>set_compression_strategy</h3>
<pre>    $png-&gt;set_compression_strategy ($argument);
</pre>
<p>⛐🤪⚠ Untested function corresponding to &quot;png_set_compression_strategy&quot;. Takes one integer argument.</p>
<p>Sets the &quot;strategy&quot; parameter of &quot;deflateInit2&quot; when writing PNG image data. Setting this with libpng overrides libpng's default behaviour of changing the value depending on the filter in use. For zlib, the argument is either 0 for default behaviour, or 1 to 4. See the &quot;zlib documentation&quot;. libpng uses the default strategy 0 (&quot;Z_DEFAULT_STRATEGY&quot;) for unfiltered image data, and 1 (&quot;Z_FILTERED&quot;) for filtered image data.</p> <h3>set_filter</h3>
<pre>    use Image::PNG::Const 'PNG_FILTER_NONE';
    $png-&gt;set_filter (PNG_FILTER_NONE);
</pre>
<p>This sets the filters which are allowed to be used for writing a PNG image. The possible values are</p>
<dl> 
<dt>PNG_NO_FILTERS</dt> 
 
<dt>PNG_FILTER_NONE</dt> 
 
<dt>PNG_FILTER_SUB</dt> 
 
<dt>PNG_FILTER_UP</dt> 
 
<dt>PNG_FILTER_AVG</dt> 
 
<dt>PNG_FILTER_PAETH</dt> 
 
<dt>PNG_ALL_FILTERS</dt> 

</dl>
<p>These can be combined using &quot;|&quot; (logical or):</p>

<pre>    use Image::PNG::Const ':all';
    set_filter ($png, PNG_FILTER_UP | PNG_FILTER_AVG);
</pre>
<p>Please see this subsection &lt;http://www.w3.org/TR/PNG/#9Filter-types&gt; of &quot;The PNG specification&quot; for the meanings of these filter types.</p>
<p>This function corresponds to &quot;png_set_filter&quot; in libpng with the second (unused) argument omitted. See &quot;Unused arguments omitted&quot;.</p> <h3>set_text_compression_level</h3>
<pre>    $png-&gt;set_text_compression_level ($argument);
</pre>
<p>⛐🤪⚠ Untested function corresponding to &quot;png_set_text_compression_level&quot;. Takes one integer argument.</p>
<p>As &quot;set_compression_level&quot; but for compressed text.</p> <h3>set_text_compression_mem_level</h3>
<pre>    $png-&gt;set_text_compression_mem_level ($argument);
</pre>
<p>⛐🤪⚠ Untested function corresponding to &quot;png_set_text_compression_mem_level&quot;. Takes one integer argument.</p>
<p>As &quot;set_compression_mem_level&quot; but for compressed text.</p> <h3>set_text_compression_window_bits</h3>
<pre>    $png-&gt;set_text_compression_window_bits ($argument);
</pre>
<p>⛐🤪⚠ Untested function corresponding to &quot;png_set_text_compression_window_bits&quot;. Takes one integer argument.</p>
<p>As &quot;set_compression_window_bits&quot; but for compressed text.</p> <h3>set_text_compression_strategy</h3>
<pre>    $png-&gt;set_text_compression_strategy ($argument);
</pre>
<p>⛐🤪⚠ Untested function corresponding to &quot;png_set_text_compression_strategy&quot;. Takes one integer argument.</p>
<p>As &quot;set_compression_strategy&quot; but for compressed text.</p> <h2>Other chunks</h2>
<p>These routines deal with the other possible chunks of PNGs.</p>
<p>The getter and setter routines for all other chunks are designed so that the return value of &quot;get_wXYZ&quot; is able to be used directly as the value for &quot;set_wXYZ&quot;, so the values of chunks can easily be copied from one PNG to another.</p>

<pre>    my $values = $png1-&gt;get_wXYZ ();
    $png2-&gt;set_wXYZ ($values);
</pre>
<p>If the chunk is not present, or if the chunk is not supported by the user's version of libpng, the return value of &quot;get_wXYZ&quot; is the undefined value.</p> <h3>bKGD</h3>
<p>The background color of the PNG image.</p>
<p>See this subsection &lt;http://www.w3.org/TR/PNG/#11bKGD&gt; of &quot;The PNG specification&quot; for information on the PNG standards for the background chunk.</p>
<p><i>get_bKGD</i></p>

<pre>    my $bkgd = $png-&gt;get_bKGD ();
</pre>
<p>Get the bKGD (background) chunk of the image.</p>
<p>The return value is a hash with the following keys, depending on the color type of the image:</p>
<dl> 
<dt>index</dt> 
<dd>For palette color types, this is the offset into the palette.</dd> 
<dt>gray</dt> 
<dd>For grayscale color types.</dd> 
<dt>red</dt> 
 
<dt>green</dt> 
 
<dt>blue</dt> 

</dl>
<p>This function corresponds to &quot;png_get_bKGD&quot; in libpng with a hash function instead of a &quot;png_color&quot; struct.</p>
<p><i>set_bKGD</i></p>

<pre>    $png-&gt;set_bKGD ($bkgd);
</pre>
<p>Set the bKGD (background) chunk of the image. $bkgd is a hash reference. The keys of the hash reference are as described in &quot;get_bKGD&quot;.</p>
<p>This function corresponds to &quot;png_set_bKGD&quot; in libpng with a hash function instead of a &quot;png_color&quot; struct.</p> <h3>cHRM</h3>
<p>See this subsection &lt;http://www.w3.org/TR/PNG/#11cHRM&gt; of &quot;The PNG specification&quot; &quot;cHRM Primary chromaticities and white point&quot;.</p>
<p><i>get_cHRM</i></p>

<pre>    my $cHRM = $png-&gt;get_cHRM ();
</pre>
<p>Get the cHRM chunk as a hash reference.</p>
<p>The keys of the hash are white_x, white_y, red_x, red_y, green_x, green_y, blue_x, blue_y.</p>
<p>The values of the hash are floating point numbers between 0 and 1.</p>
<p>This function corresponds to &quot;png_get_cHRM&quot; in libpng with a hash reference supplying the arguments. The hash's keys correspond to the names of the &quot;double&quot; arguments in libpng.</p>
<p><i>get_cHRM_XYZ</i></p>

<pre>    my $cHRM = $png-&gt;get_cHRM_XYZ ();
</pre>
<p>Get the cHRM chunk as a hash reference for the XYZ color space.</p>
<p>The keys of the hash are red_x, red_y, red_z, green_x, green_y, green_z, blue_x, blue_y, blue_z.</p>
<p>The values of the hash are floating point numbers between 0 and 1.</p>
<p>This function corresponds to &quot;png_get_cHRM_XYZ&quot; in libpng with a hash reference supplying the arguments. The hash's keys correspond to the names of the &quot;double&quot; arguments in libpng.</p>
<p><i>set_cHRM</i></p>

<pre>    $png-&gt;set_cHRM (\%cHRM);
</pre>
<p>Set the cHRM chunk from a hash reference.</p>
<p>The keys of the hash are as for &quot;get_cHRM&quot;. The values are floating point numbers between 0 and 1.</p>
<p>This function corresponds to &quot;png_set_cHRM&quot; in libpng with a hash reference instead of the &quot;double&quot; arguments.</p>
<p><i>set_cHRM_XYZ</i></p>

<pre>    $png-&gt;set_cHRM_XYZ (\%cHRM);
</pre>
<p>Set the cHRM chunk from a hash reference for the XYZ color space.</p>
<p>The keys of the hash are as for &quot;get_cHRM_XYZ&quot;. The values are floating point numbers between 0 and 1. The &quot;Y&quot; values &quot;red_y&quot;, &quot;green_y&quot;, and &quot;blue_y&quot; should sum to 1. If you supply values outside the allowed range, libpng corrects them silently on writing rather than producing an error.</p>
<p>This function corresponds to &quot;png_set_cHRM_XYZ&quot; in libpng with a hash reference instead of the &quot;double&quot; arguments.</p> <h3>eXIf</h3>
<p>The &quot;eXIf&quot; chunk is an extension to the PNG specification. See &lt;http://www.simplesystems.org/png-group/proposals/eXIf/&gt;. Support for this chunk was added in version 0.50 of this module.</p>
<p><i>get_eXIf</i></p>

<pre>    my $exif = $png-&gt;get_eXIf ();
</pre>
<p>This retrieves the &quot;eXIf&quot; chunk from $png but does not process the internal information.</p>
<p><i>set_eXIf</i></p>

<pre>    $png-&gt;set_eXIf ($exif);
</pre>
<p>libpng checks whether the chunk's first two bytes are either &quot;II&quot; for little-endian (from Intel) or &quot;MM&quot; for big-endian (from Motorola) then adds the entire chunk, including the first two bytes, to the PNG.</p>
<p>⛐🤪⚠ As of December 2020, there appears to be a bug in libpng in which the eXIf chunk is added twice, causing a warning of the form &quot;libpng warning: eXIf: duplicate&quot; on reading a PNG file back in. See &lt;https://github.com/glennrp/libpng/pull/351&gt;.</p> <h3>gAMA</h3>
<p>See this subsection &lt;http://www.w3.org/TR/PNG/#11gAMA&gt; of &quot;The PNG specification&quot;.</p>
<p><i>get_gAMA</i></p>

<pre>    my $gamma = $png-&gt;get_gAMA ();
</pre>
<p>Get the gamma value or gAMA chunk. The return value is a floating-point number.</p>
<p>This function corresponds to &quot;png_get_gAMA&quot; in libpng</p>
<p><i>set_gAMA</i></p>

<pre>    $png-&gt;set_gAMA (0.2);
</pre>
<p>Set the gamma value or gAMA chunk.</p>
<p>This function corresponds to &quot;png_set_gAMA&quot; in libpng</p> <h3>hIST</h3>
<p>See this subsection &lt;http://www.w3.org/TR/PNG/#11hIST&gt; of &quot;The PNG specification&quot;.</p>
<p><i>get_hIST</i></p>

<pre>    my $hist = $png-&gt;get_hIST ();
</pre>
<p>If the PNG file contains a histogram, the return value is array reference, otherwise it is the undefined value. The number of entries in the array reference is the same as in the palette.</p>
<p>This function corresponds to &quot;png_get_hIST&quot; in libpng</p>
<p><i>set_hIST</i></p>

<pre>    $png-&gt;set_hIST (\@hist);
</pre>
<p>Set the histogram of frequencies of the colors of a paletted (&quot;PLTE&quot;) image. The entries of the histogram are 16 bit unsigned integers, so the maximum value that can be entered is 65535 = 2^16 - 1. Larger numbers and floating point numbers will cause a warning to be printed and the value to be set to zero. The histogram must have exactly the same number of entries as the palette or the call will fail with a warning. A histogram cannot be added to an image without a palette. A call to set_hIST for an image without a palette will cause a warning and return without setting the value.</p>
<p>(I'm not sure of the best form of error handling for this function so it may change in future versions to have errors for a bad histogram rather than warnings.)</p>
<p>This function corresponds to &quot;png_set_hIST&quot; in libpng</p> <h3>iCCP</h3>
<p>See this subsection &lt;http://www.w3.org/TR/PNG/#11iCCP&gt; of &quot;The PNG specification&quot;.</p>
<p><i>get_iCCP</i></p>

<pre>    my $iccp = $png-&gt;get_iCCP ();
</pre>
<p>The return value is a hash with two keys,</p>
<dl> 
<dt>name</dt> 
<dd>The name of the profile.</dd> 
<dt>profile</dt> 
<dd>The color profile.</dd>
</dl>
<p>The &quot;compression_type&quot; value, which is always 0, is not returned. See &quot;Unused arguments omitted&quot;.</p>
<p>This function corresponds to &quot;png_get_iCCP&quot; in libpng.</p>
<p><i>set_iCCP</i></p>

<pre>    $png-&gt;set_iCCP ({name =&gt; 'name', profile =&gt; 'profile'});
</pre>
<p>This function corresponds to &quot;png_set_iCCP&quot; in libpng. For details of the arguments, see &quot;get_iCCP&quot;. A &quot;compression_type&quot; argument, which must always be 0 anyway, is ignored. See &quot;Unused arguments omitted&quot;.</p> <h3>oFFs</h3>
<p>This is an extension to the PNG specification. See &lt;http://www.libpng.org/pub/png/spec/1.1/pngext-1.1.0-pdg.html#C.oFFs&gt;.</p>
<p><i>get_oFFs</i></p>

<pre>    my $phys = $png-&gt;get_oFFs ();
</pre>
<p>Get oFFs chunk. Return value is a hash reference</p>
<p>This function corresponds to &quot;png_get_oFFs&quot; in libpng</p>
<p><i>set_oFFs</i></p>

<pre>    $png-&gt;set_oFFs ({x_offset =&gt; 1, y_offset =&gt; 1, unit_type =&gt; 0});
</pre>
<p>Set oFFs chunk. See the specification linked above for the meanings of the parameters. If &quot;unit_type&quot; is not 0 or 1, a warning is produced.</p>
<p>This function corresponds to &quot;png_set_oFFs&quot; in libpng</p> <h3>pCAL</h3>
<p>pCAL is an extension of the PNG specification which allows one to associate pixels in the PNG image with non-image data such as a heat map. See &lt;http://www.libpng.org/pub/png/spec/1.1/pngext-1.1.0-pdg.html#C.pCAL&gt;.</p>
<p>To test whether your version of libpng supports &quot;the pCAL extension&quot;, use &quot;libpng_supports&quot; with argument '&quot;pCAL&quot;':</p>

<pre>    if (libpng_supports ('pCAL')) {
        # do something
    }
</pre>
<p><i>get_pCAL</i></p>

<pre>    my $pcal = $png-&gt;get_pCAL ();
</pre>
<p>The return value is a hash reference with the following keys:</p>
<dl> 
<dt>params</dt> 
<dd>If this exists, its value is a reference to an array containing the parameter list of the pCAL chunk, which are floating point numbers. Within the PNG file chunk, these parameters are stored as strings representing floating point numbers, but you can pass in Perl floating point numbers rather than strings. The number of parameters you should set is fixed by the &quot;type&quot; parameter. Refer to the PNG specification for full details.</dd> 
<dt>purpose</dt> 
<dd>The purpose string of the pCAL chunk.</dd> 
<dt>type</dt> 
<dd>The equation type as a number, from 0 to 3. See the PNG specification for the meanings. Other numbers cause an error.</dd> 
<dt>units</dt> 
<dd>The units as a string. See the PNG specification for details.</dd> 
<dt>x0</dt> 
<dd>The zero value for the equation, an integer.</dd> 
<dt>x1</dt> 
<dd>The max value for the equation, an integer.</dd>
</dl>
<p>This function corresponds to &quot;png_get_pCAL&quot; in libpng</p>
<p><i>set_pCAL</i></p>

<pre>    $png-&gt;set_pCAL (\%values);
</pre>
<p>See &quot;get_pCAL&quot; for the parameters of %values.</p>
<p>This function corresponds to &quot;png_set_pCAL&quot; in libpng</p> <h3>pHYs</h3>
<p>See this subsection &lt;http://www.w3.org/TR/PNG/#11pHYs&gt; of &quot;The PNG specification&quot;.</p>
<p><i>get_pHYs</i></p>

<pre>    my $phys = $png-&gt;get_pHYs ();
</pre>
<p>The return value is a hash reference with the keys</p>
<dl> 
<dt>res_x</dt> 
 
<dt>res_y</dt> 
 
<dt>unit_type</dt> 
<dd>Is either 0 or 1.</dd>
</dl>
<p>This function corresponds to &quot;png_get_pHYs&quot; in libpng</p>
<p><i>set_pHYs</i></p>

<pre>    $png-&gt;set_pHYs ({res_x =&gt; 1, res_y =&gt; 1, unit_type =&gt; 1});
</pre>
<p>This function corresponds to &quot;png_set_pHYs&quot; in libpng</p> <h3>PLTE</h3>
<p>See this subsection &lt;http://www.w3.org/TR/PNG/#11PLTE&gt; of &quot;The PNG specification&quot; for information on the PNG standards for the palette chunk.</p>
<p><i>get_palette_max</i></p>

<pre>    my $pmax = $png-&gt;get_palette_max ();
</pre>
<p>If your libpng supports it, this will return the maximum palette index found in the image, or &quot;-1&quot; if the palette was not checked, or &quot;0&quot; if no palette was found.</p>
<p>To test whether your version of libpng supports &quot;get_palette_max&quot;, use &quot;libpng_supports&quot; with argument '&quot;GET_PALETTE_MAX&quot;':</p>

<pre>    if (libpng_supports ('GET_PALETTE_MAX')) {
        # do something
    }
</pre>
<p>⛐🤪⚠ This function is implemented but so far it is not very clear to me what it does, since, for example, it returns zero for the test image <i>t/tantei-san.png</i> which is an image with a fully-used 256-color palette. I've asked about it on the libpng mailing list &lt;https://sourceforge.net/p/png-mng/mailman/png-mng-implement/?viewmonth=202012&amp;viewday=14&gt;, but so far nobody has responded.</p>
<p><i>get_PLTE</i></p>

<pre>     my $colors = $png-&gt;get_PLTE ();
     # Get the green value of the twentieth entry in the palette.
     my $green = $colors-&gt;[20]-&gt;{green};
</pre>
<p>This function gets the palette from the PNG. The return value is an array reference containing the palette. This array contains hash references with the values &quot;green&quot;, &quot;blue&quot; and &quot;red&quot; for the color of each pixel in the palette. If the PNG has no palette, it returns an undefined value.</p>
<p>A PNG image may or may not contain a palette. To check whether the image contains a palette, use something of the following form:</p>

<pre>     use Image::PNG::Const ':all';
     my $color_type = $png-&gt;get_color_type ();
     if ($color_type == PNG_COLOR_TYPE_PALETTE) {
         # The PNG uses a palette.
     }
</pre>
<p>A PNG image may also contain a palette even when the &quot;color_type&quot; does not indicate that. To check for that case, use &quot;get_valid&quot;.</p>
<p>This function corresponds to &quot;png_get_PLTE&quot; in libpng.</p>
<p><i>set_PLTE</i></p>

<pre>    $png-&gt;set_PLTE ($palette);
</pre>
<p>Set the palette of $png. The argument is an array reference containing hash references. There is one hash reference for each palette entry. The hash references contain three fields, red, green, and blue, corresponding to the pixel value for that palette entry. Other values in the hash references are ignored. For example,</p>

<pre>    $png-&gt;set_PLTE ([{red =&gt; 1, green =&gt; 99, blue =&gt; 0x10},
                     {red =&gt; 0xFF, green =&gt; 0xFF, blue =&gt; 0xFF}]);
</pre>
<p>creates a palette with two entries in $png.</p>
<p>This function corresponds to &quot;png_set_PLTE&quot; in libpng.</p> <h3>sBIT</h3>
<p>See this subsection &lt;http://www.w3.org/TR/PNG/#11sBIT&gt; of &quot;The PNG specification&quot;.</p>
<p><i>get_sBIT</i></p>

<pre>    my $sbit = $png-&gt;get_sBIT ();
</pre>
<p>The return value is a hash reference containing integer values for the keys &quot;red&quot;, &quot;blue&quot;, &quot;green&quot;, &quot;gray&quot; and &quot;alpha&quot;, depending on the &quot;color_type&quot; of $png.</p>
<p>⛐🤪⚠ Prior to version 0.50 of this module, get_sBIT wrote values of 0 for all of the keys, regardless of the &quot;color_type&quot;, causing errors in some circumstances. From version 0.50, hash keys are not entered if the &quot;color_type&quot; of the image makes them invalid.</p>
<p>This function corresponds to &quot;png_get_sBIT&quot; in libpng</p>
<p><i>set_sBIT</i></p>

<pre>    $png-&gt;set_sBIT ({red =&gt; 1, blue =&gt; 2, green =&gt; 3});
</pre>
<p>The argument is a hash reference containing integer values for the keys &quot;red&quot;, &quot;blue&quot;, &quot;green&quot;, &quot;gray&quot;, and &quot;alpha&quot;, as required by the &quot;color_type&quot; of $png.</p>
<p>This function corresponds to &quot;png_set_sBIT&quot; in libpng</p> <h3>sCAL</h3>
<p>This is an extension to the PNG specification. See &lt;http://www.libpng.org/pub/png/spec/1.1/pngext-1.1.0-pdg.html#C.sCAL&gt;.</p>
<p>To test whether your version of libpng supports &quot;the sCAL chunk&quot;, use &quot;libpng_supports&quot; with argument '&quot;sCAL&quot;':</p>

<pre>    if (libpng_supports ('sCAL')) {
        # do something
    }
</pre>
<p><i>get_sCAL</i></p>

<pre>    my $scal = $png-&gt;get_sCAL ();
</pre>
<p>The returned hash value contains the following keys:</p>
<dl> 
<dt>unit</dt> 
<dd>The unit type, which is either PNG_SCALE_UNKNOWN, PNG_SCALE_METER, or PNG_SCALE_RADIAN.</dd> 
<dt>width</dt> 
<dd>The width, as a string.</dd> 
<dt>height</dt> 
<dd>The height, as a string.</dd>
</dl>
<p>This function corresponds to &quot;png_get_sCAL_s&quot; in libpng. Note that this uses the sCAL_s function rather than the get_sCAL and the returned values are the strings themselves rather than parsed numbers.</p>
<p><i>set_sCAL</i></p>

<pre>    $png-&gt;set_sCAL ($scal);
</pre>
<p>$scal is a hash reference containing the keys described in &quot;get_sCAL&quot;.</p>
<p>This function corresponds to &quot;png_set_sCAL_s&quot; in libpng. Note that this uses the &quot;set_sCAL_s&quot; function rather than &quot;set_sCAL&quot; and the input values are the strings themselves rather than numbers.</p> <h3>sPLT</h3>
<p>See this subsection &lt;http://www.w3.org/TR/PNG/#11sPLT&gt; of &quot;The PNG specification&quot;.</p>
<p><i>get_sPLT</i></p>
<p>⛐🤪⚠ Provisional. See &quot;set_sPLT&quot; for documentation, the return value is like the input of that.</p>
<p><i>set_sPLT</i></p>

<pre>    $png-&gt;set_sPLT ([{ name =&gt; 'palette', depth =&gt; 8, entries =&gt; [{red =&gt; 1, blue =&gt; 2},]}]);
</pre>
<p>Set suggested palettes. The input is an array reference containing hash references with the following fields:</p>
<dl> 
<dt>name</dt> 
<dd>The name of the suggested palette.</dd> 
<dt>depth</dt> 
<dd>The depth of the suggested palette.</dd> 
<dt>entries</dt> 
<dd>The entries of the palette. This is an array reference containing hash references with keys as follows:</dd>
</dl> <dl> 
<dt>red</dt> 
 
<dt>blue</dt> 
 
<dt>green</dt> 
 
<dt>frequency</dt> 
 
<dt>alpha</dt> 

</dl> 
<p>The field &quot;nentries&quot; which is returned by &quot;get_sPLT&quot; does not need to be specified, it is calculated from the length of &quot;entries&quot;.</p> <h3>sRGB</h3>
<p>See this subsection &lt;http://www.w3.org/TR/PNG/#11sRGB&gt; of &quot;The PNG specification&quot;.</p>
<p><i>get_sRGB</i></p>

<pre>    my $sRGB = $png-&gt;get_sRGB ();
</pre>
<p>The return value is an integer number corresponding to one of the following:</p>
<dl> 
<dt>PNG_sRGB_INTENT_SATURATION</dt> 
 
<dt>PNG_sRGB_INTENT_PERCEPTUAL</dt> 
 
<dt>PNG_sRGB_INTENT_ABSOLUTE</dt> 
 
<dt>PNG_sRGB_INTENT_RELATIVE</dt> 

</dl>
<p>This function corresponds to &quot;png_get_sRGB&quot; in libpng</p>
<p><i>set_sRGB</i></p>

<pre>    $png-&gt;set_sRGB ($srgb);
</pre>
<p>$srgb is one of the values described in &quot;get_sRGB&quot;.</p>
<p>This function corresponds to &quot;png_set_sRGB&quot; in libpng</p> <h3>tIME</h3>
<p>See this subsection &lt;http://www.w3.org/TR/PNG/#11timestampinfo&gt; of &quot;The PNG specification&quot; for information on the PNG standards for time stamp information.</p>
<p><i>get_tIME</i></p>

<pre>    my $time = $png-&gt;get_tIME ();
    if ($time &amp;&amp; $time-&gt;{year} &lt; 2005) {
        warn &quot;Your PNG is now getting old. Don't forget to oil it to prevent rust.&quot;;
    }
</pre>
<p>The return value is either the undefined value, if no &quot;tIME&quot; chunk exists in the PNG, or a hash reference containing fields &quot;year&quot;, &quot;month&quot;, &quot;day&quot;, &quot;hour&quot;, &quot;minute&quot; and &quot;second&quot;. &quot;month&quot; and &quot;day&quot; start from 1 rather than 0.</p>
<p>The &quot;modification time value&quot; of the PNG image is a chunk written into the PNG file itself, and may not have the same value as the operating system's modification time for the file. The tIME chunk is not a compulsory requirement for PNG files, and most PNG image files do not contain this chunk. PNG tIME chunks do not contain a time zone. According to this subsection &lt;http://www.w3.org/TR/PNG/#11tIME&gt; of &quot;The PNG specification&quot;, &quot;Universal Time (UTC) should be specified rather than local time.&quot;</p>
<p>This function corresponds to &quot;png_get_tIME&quot; in libpng, with a Perl hash reference substituted for the C struct &quot;png_timep&quot; used in libpng.</p>
<p><i>set_tIME</i></p>

<pre>    # Set the time to &quot;now&quot;
    $png-&gt;set_tIME ();
    # Set the time
    $png-&gt;set_tIME ({year =&gt; 1999, month =&gt; 12});
</pre>
<p>Set the modification time of the PNG to the values given by the argument, a hash reference containing the fields &quot;year&quot;, &quot;month&quot;, &quot;day&quot; for the day of the month, &quot;hour&quot;, &quot;minute&quot;, and &quot;second&quot;. The numbering for &quot;month&quot; and &quot;day&quot; is from 1, not 0. If any of year, hour, minute or second is omitted from the hash reference, these are set to zero. If month or day are omitted, these are set to 1. PNG tIME chunks do not contain a time zone. According to this subsection &lt;http://www.w3.org/TR/PNG/#11tIME&gt; of &quot;The PNG specification&quot;, &quot;Universal Time (UTC) should be specified rather than local time.&quot; If the entire argument is omitted or contains an invalid value, the time is set to the current time.</p>
<p>This function corresponds to &quot;png_set_tIME&quot; in libpng, with a Perl hash reference substituted for the C struct &quot;png_timep&quot; used in libpng.</p> <h3>tRNS</h3>
<p>See this subsection &lt;http://www.w3.org/TR/PNG/#11tRNS&gt; of &quot;The PNG specification&quot;.</p>
<p><i>get_tRNS</i></p>

<pre>    my $trns = $png-&gt;get_tRNS ();
</pre>
<p>Get the &quot;tRNS&quot; chunk. If the image is a palette type, this is an array reference. If the image is a non-palette type, this is a hash containing values for the keys red, green, blue, and gray.</p>
<p><i>set_tRNS</i></p>

<pre>    $png-&gt;set_tRNS ($trns);
</pre>
<p>Set the &quot;tRNS&quot; chunk. If the image is a palette type, $trns is a reference to an array of positive or zero values between 0 and 255 of the same size as the palette. It must not contain more than 256 values. If the image is not a palette type, $trns is a hash reference containing values for the keys red, green, blue and gray.</p> <h2>Libpng transformations</h2> <h3>set_bgr</h3>
<pre>    $png-&gt;set_bgr ();
</pre>
<p>⛐🤪⚠ Untested. Flips RGB to BGR. See the libpng manual for details.</p>
<p>To test whether your version of libpng supports &quot;set_bgr&quot;, for a read object, use &quot;libpng_supports&quot; with argument '&quot;READ_BGR&quot;'.</p>

<pre>    if (libpng_supports ('READ_BGR')) {
        # do something
    }
</pre>
<p>For a write object, use argument '&quot;WRITE_BGR&quot;'.</p>
<p>This function corresponds to &quot;png_set_bgr&quot; in libpng</p> <h3>set_expand</h3>
<pre>    $png-&gt;set_expand ();
</pre>
<p>Set transformation in $png such that paletted images are expanded to RGB, grayscale images of bit-depth less than 8 are expanded to 8-bit images, and tRNS chunks are expanded to alpha channels.</p>
<p>To test whether your version of libpng supports &quot;set_expand&quot;, use &quot;libpng_supports&quot; with argument '&quot;READ_EXPAND&quot;':</p>

<pre>    if (libpng_supports ('READ_EXPAND')) {
        # do something
    }
</pre>
<p>This function corresponds to &quot;png_set_expand&quot; in libpng</p> <h3>set_expand_16</h3>
<pre>    $png-&gt;set_expand_16 ();
</pre>
<p>⛐🤪⚠ Untested.</p>
<p>To test whether your version of libpng supports &quot;set_expand_16&quot;, use &quot;libpng_supports&quot; with argument '&quot;READ_EXPAND_16&quot;':</p>

<pre>    if (libpng_supports ('READ_EXPAND_16')) {
        # do something
    }
</pre>
<p>This function corresponds to &quot;png_set_expand_16&quot; in libpng</p> <h3>set_expand_gray_1_2_4_to_8</h3>
<pre>    $png-&gt;set_expand_gray_1_2_4_to_8 ();
</pre>
<p>⛐🤪⚠ Untested.</p>
<p>To test whether your version of libpng supports &quot;set_expand_gray_1_2_4_to_8&quot;, use &quot;libpng_supports&quot; with argument '&quot;READ_EXPAND&quot;':</p>

<pre>    if (libpng_supports ('READ_EXPAND')) {
        # do something
    }
</pre>
<p>This function corresponds to &quot;png_set_expand_gray_1_2_4_to_8&quot; in libpng</p> <h3>set_gray_to_rgb</h3>
<pre>    $png-&gt;set_gray_to_rgb ();
</pre>
<p>Convert a grayscale PNG file to RGB format on reading.</p>
<p>To test whether your version of libpng supports &quot;set_gray_to_rgb&quot;, use &quot;libpng_supports&quot; with argument '&quot;READ_GRAY_TO_RGB&quot;':</p>

<pre>    if (libpng_supports ('READ_GRAY_TO_RGB')) {
        # do something
    }
</pre>
<p>This function corresponds to &quot;png_set_gray_to_rgb&quot; in libpng</p> <h3>set_invert_alpha</h3>
<pre>    $png-&gt;set_invert_alpha ();
</pre>
<p>⛐🤪⚠ Untested. See the libpng manual for details.</p>
<p>To test whether your version of libpng supports &quot;set_invert_alpha&quot;, use &quot;libpng_supports&quot; with argument '&quot;READ_INVERT_ALPHA&quot;':</p>

<pre>    if (libpng_supports ('READ_INVERT_ALPHA')) {
        # do something
    }
</pre>
<p>This function corresponds to &quot;png_set_invert_alpha&quot; in libpng</p> <h3>set_invert_mono</h3>
<pre>    $png-&gt;set_invert_mono ();
</pre>
<p>Invert monochrome images. See the libpng manual for details.</p>
<p>To test whether your version of libpng supports &quot;set_invert_mono&quot;, use &quot;libpng_supports&quot; with argument '&quot;READ_INVERT&quot;':</p>

<pre>    if (libpng_supports ('READ_INVERT')) {
        # do something
    }
</pre>
<p>This function corresponds to &quot;png_set_invert_mono&quot; in libpng</p> <h3>set_packing</h3>
<pre>    $png-&gt;set_packing ();
</pre>
<p>When reading a PNG, expand the image to 1 pixel per byte for bit-depths 1, 2 and 4 without changing the order of the pixels. If this is not called, the pixels of bit_depths 1, 2 and 4 are packed into bytes as small as possible, for example, 8 pixels per byte for 1-bit files. See the libpng manual for details. See also &quot;set_packswap&quot;.</p>
<p>To test whether your version of libpng supports &quot;set_packing&quot;, for a read object, use &quot;libpng_supports&quot; with argument '&quot;READ_PACK&quot;'.</p>

<pre>    if (libpng_supports ('READ_PACK')) {
        # do something
    }
</pre>
<p>For a write object, use argument '&quot;WRITE_PACK&quot;'.</p>
<p>This function corresponds to &quot;png_set_packing&quot; in libpng</p> <h3>set_packswap</h3>
<pre>    $png-&gt;set_packswap ();
</pre>
<p>Swaps the bits of 1, 2, or 4 bits/pixel images. The default for PNG image is to put the left pixel into the highest part of the byte, so for example if the bit depth is 1, the pixels from left to right go into a byte as values 128 for the leftmost, 64, 32, 16, 8, 4, 2, then 1 for the rightmost pixel. This call reverses that behavior so that the pixels in a byte go 1 for the leftmost, 2, ..., then 128 for the rightmost. See the libpng manual for details.</p>
<p>To test whether your version of libpng supports &quot;set_packswap&quot;, for a read object, use &quot;libpng_supports&quot; with argument '&quot;READ_PACKSWAP&quot;'.</p>

<pre>    if (libpng_supports ('READ_PACKSWAP')) {
        # do something
    }
</pre>
<p>For a write object, use argument '&quot;WRITE_PACKSWAP&quot;'.</p>
<p>This function corresponds to &quot;png_set_packswap&quot; in libpng</p> <h3>set_palette_to_rgb</h3>
<pre>    $png-&gt;set_palette_to_rgb ();
</pre>
<p>⛐🤪⚠ Untested. See the libpng manual for details.</p>
<p>To test whether your version of libpng supports &quot;set_palette_to_rgb&quot;, use &quot;libpng_supports&quot; with argument '&quot;READ_EXPAND&quot;':</p>

<pre>    if (libpng_supports ('READ_EXPAND')) {
        # do something
    }
</pre>
<p>This function corresponds to &quot;png_set_palette_to_rgb&quot; in libpng</p> <h3>set_scale_16</h3>
<pre>    $png-&gt;set_scale_16 ()
</pre>
<p>⛐🤪⚠ Untested.</p>
<p>To test whether your version of libpng supports &quot;set_scale_16&quot;, use &quot;libpng_supports&quot; with argument '&quot;READ_SCALE_16_TO_8&quot;':</p>

<pre>    if (libpng_supports ('READ_SCALE_16_TO_8')) {
        # do something
    }
</pre>
<p>This function corresponds to &quot;png_set_scale_16&quot; in libpng</p> <h3>set_strip_16</h3>
<pre>    $png-&gt;set_strip_16 ();
</pre>
<p>Strip the pixels of a PNG stream with 16 bits per channel to 8 bits per channel.</p>
<p>To test whether your version of libpng supports &quot;set_strip_16&quot;, use &quot;libpng_supports&quot; with argument '&quot;READ_STRIP_16_TO_8&quot;':</p>

<pre>    if (libpng_supports ('READ_STRIP_16_TO_8')) {
        # do something
    }
</pre>
<p>This function corresponds to &quot;png_set_strip_16&quot; in libpng</p> <h3>set_strip_alpha</h3>
<pre>    $png-&gt;set_strip_alpha ();
</pre>
<p>Strip the alpha channel of a PNG stream.</p>
<p>To test whether your version of libpng supports &quot;set_strip_alpha&quot;, use &quot;libpng_supports&quot; with argument '&quot;READ_STRIP_ALPHA&quot;':</p>

<pre>    if (libpng_supports ('READ_STRIP_ALPHA')) {
        # do something
    }
</pre>
<p>This function corresponds to &quot;png_set_strip_alpha&quot; in libpng</p> <h3>set_swap</h3>
<pre>    $png-&gt;set_swap ();
</pre>
<p>⛐🤪⚠ Untested. Swaps around the bytes of 16 bits/pixel images. See the libpng manual for details.</p>
<p>To test whether your version of libpng supports &quot;set_swap&quot;, use &quot;libpng_supports&quot; with argument '&quot;READ_SWAP&quot;':</p>

<pre>    if (libpng_supports ('READ_SWAP')) {
        # do something
    }
</pre>
<p>This function corresponds to &quot;png_set_swap&quot; in libpng</p> <h3>set_swap_alpha</h3>
<pre>    $png-&gt;set_swap_alpha ();
</pre>
<p>⛐🤪⚠ Untested. See the libpng manual for details.</p>
<p>To test whether your version of libpng supports &quot;set_swap_alpha&quot;, use &quot;libpng_supports&quot; with argument '&quot;READ_SWAP_ALPHA&quot;':</p>

<pre>    if (libpng_supports ('READ_SWAP_ALPHA')) {
        # do something
    }
</pre>
<p>This function corresponds to &quot;png_set_swap_alpha&quot; in libpng</p> <h3>set_tRNS_to_alpha</h3>
<pre>    $png-&gt;set_tRNS_to_alpha
</pre>
<p>⛐🤪⚠ Untested. See the libpng manual for details.</p>
<p>To test whether your version of libpng supports &quot;set_tRNS_to_alpha&quot;, use &quot;libpng_supports&quot; with argument '&quot;READ_EXPAND&quot;':</p>

<pre>    if (libpng_supports ('READ_EXPAND')) {
        # do something
    }
</pre>
<p>This function corresponds to &quot;png_set_tRNS_to_alpha&quot; in libpng</p> <h2>Other libpng functions</h2> <h3>get_chunk_cache_max</h3>
<pre>    my $max = $png-&gt;get_chunk_cache_max ();
</pre>
<p>Get the maximum number of ancilliary chunks allowed. See also &quot;set_chunk_cache_max&quot;.</p>
<p>To test whether your version of libpng supports &quot;get_chunk_cache_max&quot;, use &quot;libpng_supports&quot; with argument '&quot;CHUNK_CACHE_MAX&quot;':</p>

<pre>    if (libpng_supports ('CHUNK_CACHE_MAX')) {
        # do something
    }
</pre>
<p>This function corresponds to &quot;png_png_get_chunk_cache_max&quot; in libpng</p> <h3>get_rgb_to_gray_status</h3>
<pre>    my $badpixels = $png-&gt;get_rgb_to_gray_status ();
</pre>
<p>Returns a true value if there were some non-gray pixels in an RGB image after calling &quot;set_rgb_to_gray&quot;.</p>
<p><i>Saving bandwidth</i></p>
<p>Try this one weird old &quot;get_rgb_to_gray_status&quot; trick to check whether an image marked as RGB is really monochrome or not.</p>

<pre>    use utf8;
    use FindBin '$Bin';
    use Image::PNG::Libpng ':all';
    use Image::PNG::Const ':all';
    
    my $file = 'life.png';
    print &quot;Size before: &quot;, -s $file, &quot;\n&quot;;
    my $png = create_reader ($file);
    $png-&gt;read_info ();
    $png-&gt;set_rgb_to_gray ();
    if ($png-&gt;get_rgb_to_gray_status ()) {
        print &quot;The image contained non-gray pixels.\n&quot;;
    }
    else {
        print &quot;The image was grayscale already.\n&quot;;
    }
    $png-&gt;read_image ();
    $png-&gt;read_end ();
    my $wpng = $png-&gt;copy_png ();
    my $ihdr = $wpng-&gt;get_IHDR ();
    $ihdr-&gt;{color_type}  = PNG_COLOR_TYPE_GRAY;
    $wpng-&gt;set_IHDR ($ihdr);
    my $after = &quot;life-gray.png&quot;;
    $wpng-&gt;write_png_file ($after);
    print &quot;Size after: &quot;, -s $after, &quot;\n&quot;;
    
    if (! png_compare ($file, $after)) {
        print &quot;The two files contain exactly the same image data.\n&quot;;
    }
    else {
        print &quot;The two files contain different image data.\n&quot;;
    }
</pre>
<p>(This example is included as <i>examples/xkcd.pl</i> &lt;https://fastapi.metacpan.org/source/BKB/Image-PNG-Libpng-0.60/examples/xkcd.pl&gt; in the distribution.)</p>
<p>The output looks like this:</p>

<pre>    Size before: 97299
    The image was grayscale already.
    Size after: 46956
    The two files contain exactly the same image data.
</pre>
<p>examples/life-gray.png &lt;https://fastapi.metacpan.org/source/BKB/Image-PNG-Libpng-0.60/examples/life-gray.png&gt; is included in the distribution.</p>
<p>Correct use of Image::PNG::Libpng could have spared as many as 50,000 bytes from the indignity of being sent around the internet.</p>
<p>This also illustrates the use of &quot;png_compare&quot;.</p>
<p>Original image, licence statement and copyright notice here &lt;https://xkcd.com/2391/&gt;.</p> <h3>get_user_height_max</h3>
<pre>    $png-&gt;get_user_height_max ();
</pre>
<p>Get the maximum height allowed for a PNG file. The default is 1 million pixels. These values can be changed by &quot;set_user_limits&quot;.</p>
<p>This function corresponds to &quot;png_get_user_height_max&quot; in libpng</p> <h3>get_user_width_max</h3>
<pre>    $png-&gt;get_user_width_max ();
</pre>
<p>Get the maximum width allowed for a PNG file. The default is 1 million pixels. These values can be changed by &quot;set_user_limits&quot;.</p>
<p>This function corresponds to &quot;png_get_user_width_max&quot; in libpng</p> <h3>permit_mng_features</h3>
<pre>    $png-&gt;permit_mng_features ($mask);
</pre>
<p>⛐🤪⚠ Untested. $mask is an integer containing flags. See the libpng manual for details.</p>
<p>(MNG, 'Multiple-image Network Graphics', is an image animation format related to PNG. It has not been widely adopted.)</p>
<p>To test whether your version of libpng supports &quot;permit_mng_features&quot;, use &quot;libpng_supports&quot; with argument '&quot;MNG_FEATURES&quot;':</p>

<pre>    if (libpng_supports ('MNG_FEATURES')) {
        # do something
    }
</pre>
<p>This function corresponds to &quot;png_permit_mng_features&quot; in libpng</p> <h3>set_add_alpha</h3>
<pre>    $png-&gt;set_add_alpha ($filler, $filler_loc);
</pre>
<p>⛐🤪⚠ Untested. Change $png to add an alpha channel. This only works for grayscale or RGB images with bit depth of 8 or 16. $filler contains the alpha value to assign to each pixel, and $filler_loc is either &quot;PNG_FILLER_BEFORE&quot; or &quot;PNG_FILLER_AFTER&quot;. The function of &quot;set_add_alpha&quot; is &quot;set_filler&quot; and a change of the color type to add an alpha channel. See the libpng manual for details.</p>
<p>To test whether your version of libpng supports &quot;set_add_alpha&quot;, use &quot;libpng_supports&quot; with argument '&quot;READ_FILLER&quot;':</p>

<pre>    if (libpng_supports ('READ_FILLER')) {
        # do something
    }
</pre>
<p>This function corresponds to &quot;png_set_add_alpha&quot; in libpng</p> <h3>set_alpha_mode</h3>
<pre>    $png-&gt;set_alpha_mode ($mode, $screen_gamma);
</pre>
<p>⛐🤪⚠ Untested. $mode is an integer, one of the &quot;PNG_ALPHA_*&quot; constants. $screen_gamma is a floating point number. See the libpng manual for details.</p>
<p>To test whether your version of libpng supports &quot;set_alpha_mode&quot;, use &quot;libpng_supports&quot; with argument '&quot;READ_ALPHA_MODE&quot;':</p>

<pre>    if (libpng_supports ('READ_ALPHA_MODE')) {
        # do something
    }
</pre>
<p>This function corresponds to &quot;png_set_alpha_mode&quot; in libpng</p> <h3>set_background</h3>
<pre>    $png-&gt;set_background (\%color, $bkgd_gamma_code, $need_expand, $gamma);
</pre>
<p>&quot;set_background&quot; sets the background of an image with an alpha channel or simple transparency (a &quot;tRNS&quot; chunk) with the color specified by %color. If $bkgd_gamma_code is set to &quot;PNG_BACKGROUND_GAMMA_SCREEN&quot;, it indicates that the supplied background color is in the gamma space of the display, else if it is set to &quot;PNG_BACKGROUND_GAMMA_FILE&quot;, the color is in the gamma space of the file. If $bkgd_gamma_code is set to &quot;PNG_BACKGROUND_GAMMA_UNIQUE&quot;, the value of $gamma is used, otherwise $gamma appears to be ignored and can be omitted. (This is not documented in the libpng manual or elsewhere. See &lt;https://github.com/glennrp/libpng/issues/358&gt;.)</p>
<p>If the background color is supplied at the original bit-depth for a grayscale image that is expanded to truecolor or to a higher bit-depth, $need_expand must be set to a true value, but if the background color is supplied at the expanded bit-depth, $need_expand must be set to a false value. Similarly for paletted images, if %color is supplied as a palette index ($color{index}), $need_expand must be set to a true value, but if %color is an RGB triplet, $need_expand must be set to a false value.</p>
<p>See &quot;Setting the background&quot; for an example.</p>
<p>To test whether your version of libpng supports &quot;set_background&quot;, use &quot;libpng_supports&quot; with argument '&quot;READ_BACKGROUND&quot;':</p>

<pre>    if (libpng_supports ('READ_BACKGROUND')) {
        # do something
    }
</pre> <h3>set_chunk_cache_max</h3>
<pre>    $png-&gt;set_chunk_cache_max (42);
</pre>
<p>Set the maximum number of ancilliary chunks allowed. The default is 1000. See also &quot;get_chunk_cache_max&quot;.</p>
<p>To test whether your version of libpng supports &quot;set_chunk_cache_max&quot;, use &quot;libpng_supports&quot; with argument '&quot;CHUNK_CACHE_MAX&quot;':</p>

<pre>    if (libpng_supports ('CHUNK_CACHE_MAX')) {
        # do something
    }
</pre>
<p>This function corresponds to &quot;png_png_set_chunk_cache_max&quot; in libpng</p> <h3>set_filler</h3>
<pre>    $png-&gt;set_filler ($filler, $flags);
</pre>
<p>Set transformations in $png such that a filler byte $filler is added when an 8-bit grayscale image or 24-bit RGB image is read, and a filler byte is deleted when an 8-bit grayscale image or 24-bit RGB image is written. $flags may be &quot;PNG_FILLER_BEFORE&quot; or &quot;PNG_FILLER_AFTER&quot;. An error is produced if $png has bit depth less than 8.</p>
<p>This does not change the color type of the image. See the related function &quot;set_add_alpha&quot; if you want to add an alpha channel.</p>
<p>To test whether your version of libpng supports &quot;set_filler&quot;, use &quot;libpng_supports&quot; with argument '&quot;READ_FILLER&quot;':</p>

<pre>    if (libpng_supports ('READ_FILLER')) {
        # do something
    }
</pre>
<p>This function corresponds to &quot;png_set_filler&quot; in libpng</p> <h3>set_gamma</h3>
<pre>    $png-&gt;set_gamma ($screen_gamma, $output_gamma);
</pre>
<p>⛐🤪⚠ Untested. $screen_gamma and $output_gamma should contain floating-point arguments. See the libpng manual for details.</p>
<p>To test whether your version of libpng supports &quot;set_gamma&quot;, use &quot;libpng_supports&quot; with argument '&quot;READ_GAMMA&quot;':</p>

<pre>    if (libpng_supports ('READ_GAMMA')) {
        # do something
    }
</pre>
<p>This function corresponds to &quot;png_set_gamma&quot; in libpng</p> <h3>set_quantize</h3>
<pre>    $png-&gt;set_quantize (\@palette, $ncolors, \@histogram, $full_quantize);
</pre>
<p>The @palette part must be set to a palette similar to &quot;set_PLTE&quot;. $ncolors must be the length of @palette or shorter. @histogram can be an empty array or if not it needs to be an array of integers of exactly the same length as @palette. The integers represent the frequency of the colors in @palette. These integers can range from 0 to 65355. Larger values or negative values cause an error. The final argument, $full_quantize, should be 1 for RGB images or 0 for paletted images.</p>
<p><i>Experiments in quantization</i></p>
<p>This example program experiments with two ways to quantize a PNG image, first of all using a completely random palette, and second using colors picked from the image at random:</p>

<pre>    use utf8;
    use FindBin '$Bin';
    use Image::PNG::Libpng ':all';
    my $file = &quot;wave.png&quot;;
    my $ncolors = 40;
    my $palette = randompalette ($ncolors);
    write_with_palette ($file, $palette, $ncolors, [], &quot;random&quot;);
    my $picked = points ($file, $ncolors);
    my @hist = (1) x $ncolors;
    write_with_palette ($file, $picked, $ncolors, \@hist, &quot;picked&quot;);
    exit;
    
    sub write_with_palette
    {
        my ($file, $palette, $ncolors, $hist, $name) = @_;
        my $rpng = create_reader ($file);
        $rpng-&gt;set_quantize ($palette, $ncolors, $hist, 1);
        $rpng-&gt;read_png ();
        my $wpng = copy_png ($rpng);
        $wpng-&gt;set_PLTE ($palette);
        $wpng-&gt;write_png_file (&quot;$name-$file&quot;);
    }
    
    sub points
    {
        my ($pngfile, $ncolors) = @_;
        my $png = read_png_file ($pngfile);
        my $rows = $png-&gt;get_rows ();
        my $h = $png-&gt;height ();
        my $w = $png-&gt;width ();
        my $ch = $png-&gt;get_channels ();
        my @p;
        for (0..$ncolors-1) {
            my $x = int (rand ($w));
            my $y = int (rand ($h));
            my $row = $rows-&gt;[$y];
            my @pix = split ('', substr ($row, $x*$ch, $ch));
            push @p, {
                red =&gt; ord ($pix[0]),
                green =&gt; ord ($pix[1]),
                blue =&gt; ord ($pix[2]),
            };
        }
        return \@p;
    }
    
    sub randompalette
    {
        my ($n) = @_;
        my @p;
        for (0..$n-1) {
            my %color;
            for my $c (qw!red green blue!) {
                $color{$c} = int (rand (256))
            }
            push @p, \%color;
        }
        return \@p;
    }
</pre>
<p>(This example is included as <i>examples/q.pl</i> &lt;https://fastapi.metacpan.org/source/BKB/Image-PNG-Libpng-0.60/examples/q.pl&gt; in the distribution.)</p>
<p>examples/wave.png &lt;https://fastapi.metacpan.org/source/BKB/Image-PNG-Libpng-0.60/examples/wave.png&gt; is included in the distribution.</p>
<p>examples/random-wave.png &lt;https://fastapi.metacpan.org/source/BKB/Image-PNG-Libpng-0.60/examples/random-wave.png&gt; is included in the distribution.</p>
<p>examples/picked-wave.png &lt;https://fastapi.metacpan.org/source/BKB/Image-PNG-Libpng-0.60/examples/picked-wave.png&gt; is included in the distribution.</p> <h3>set_rgb_to_gray</h3>
<pre>    $png-&gt;set_rgb_to_gray ();
    $png-&gt;set_rgb_to_gray ($error_action, $red_weight, $green_weight);
</pre>
<p>Convert a PNG image from RGB (colored) to gray. See the libpng manual for details.</p>
<p>Without arguments, the libpng default values are used for $red_weight and $green_weight, and an error action of &quot;none&quot; is chosen. If the error action is set to a value of &quot;PNG_ERROR_ACTION_WARN&quot; or &quot;PNG_ERROR_ACTION_ERROR&quot;, pixels in the RGB image where the R, G and B values are not equal will cause a warning or error respectively. To get the default values for $red_weight or $green_weight, use any negative value. See the libpng manual for details.</p>
<p>If you choose &quot;PNG_ERROR_ACTION_NONE&quot; you can find out whether there were non-RGB pixels in your image using &quot;get_rgb_to_gray_status&quot;.</p>
<p>This function corresponds to &quot;png_png_set_rgb_to_gray&quot; in libpng with $error_action having a default value of &quot;PNG_ERROR_ACTION_NONE&quot;, and $red_weight and $green_weight both set to negative values.</p>
<p><i>Convert a colored image to gray</i></p>

<pre>    use utf8;
    use FindBin '$Bin';
    use Image::PNG::Libpng ':all';
    use Image::PNG::Const ':all';
    
    my $png = create_reader (&quot;$Bin/luv.png&quot;);
    $png-&gt;read_info ();
    $png-&gt;set_rgb_to_gray ();
    $png-&gt;read_image ();
    $png-&gt;read_end ();
    my $wpng = $png-&gt;copy_png ();
    my $ihdr = $wpng-&gt;get_IHDR ();
    $ihdr-&gt;{color_type}  = PNG_COLOR_TYPE_GRAY_ALPHA;
    $wpng-&gt;set_IHDR ($ihdr);
    $wpng-&gt;write_png_file (&quot;$Bin/grayface.png&quot;);
</pre>
<p>(This example is included as <i>examples/rgb-to-gray.pl</i> &lt;https://fastapi.metacpan.org/source/BKB/Image-PNG-Libpng-0.60/examples/rgb-to-gray.pl&gt; in the distribution.)</p>
<p>examples/grayface.png &lt;https://fastapi.metacpan.org/source/BKB/Image-PNG-Libpng-0.60/examples/grayface.png&gt; is included in the distribution.</p> <h3>set_user_limits</h3>
<pre>    $png-&gt;set_user_limits ($width, $height);
</pre>
<p>This enables a user to override libpng's restrictions to one million pixels in width and one million pixels in height for a PNG image.</p>
<p>This function corresponds to &quot;png_set_user_limits&quot; in libpng</p> <h2>Other functions</h2>
<p>This section contains other functions which don't correspond to anything in libpng itself, but which have been added to the module for utility.</p> <h3>color_type_channels</h3>
<pre>    my $channels = color_type_channels ('PNG_COLOR_TYPE_RGB_ALPHA');
</pre>
<p>Returns the number of channels (the number of components of one pixel) of the specified color type.</p> <h3>copy_row_pointers</h3>
<pre>    $png-&gt;copy_row_pointers ($row_pointers);
</pre>
<p>This allows XS routines to directly set the value of the row pointers for the PNG image. The memory is copied, so whatever is in the row pointers can be freed immediately after calling this. However, the image data it points to is not copied, so this needs to be valid until the PNG is written.</p>
<p>The Perl scalar $row_pointers should be set up something like the following (where &quot;rp&quot; is the C pointer):</p>

<pre>    RETVAL = newSViv (PTR2IV (rp));
</pre>
<p>It's extracted from the Perl scalar using</p>

<pre>    rp = INT2PTR (png_byte **, SvIV (row_pointers));
</pre>
<p>where row_pointers is the &quot;SV *&quot; corresponding to $row_pointers in the Perl script. See also &quot;set_row_pointers&quot; which does the same thing but takes ownership of the memory.</p> <h3>get_chunk</h3>
<pre>    my $timechunk = $png-&gt;get_chunk ('tIME');
</pre>
<p>Get the specified chunk. This produces a fatal error if asked for the &quot;IDAT&quot; (image data) chunk, use &quot;get_rows&quot; instead. Returns &quot;undef&quot; if asked for an unknown chunk name.</p>
<p>This is used by pnginspect to get the valid chunks. See also &quot;set_chunk&quot;.</p> <h3>get_internals</h3>
<pre>    my ($png_struct, $png_info) = get_internals ($png);
</pre>
<p>This function returns the &quot;png_structp&quot; and &quot;png_infop&quot; contained in $png. The return value is a list containing the &quot;png_structp&quot; as the first argument and the &quot;png_infop&quot; as the second argument, wrapped up as references to objects of type &quot;Image::PNG::Libpng::png_struct&quot; and &quot;Image::PNG::Libpng::png_info&quot;.</p>
<p>To access the values of the pointers, use something like this:</p>

<pre>    void access_png_internals (png, info)
        SV * png;
        SV * info;
    PREINIT:
        png_struct * cpng;
        png_info * cinfo;
    CODE:
        cpng = INT2PTR (png_struct *, SvIV (png));
        cinfo = INT2PTR (png_info *, SvIV (info));
</pre>
<p>An example exists in Image::PNG::Cairo.</p> <h3>get_tRNS_palette</h3>
<pre>    $png-&gt;get_tRNS_palette ();
</pre>
<p>This is not a libpng-equivalent function.</p> <h3>image_data_diff</h3>
<pre>    my $diff = image_data_diff ('a.png', 'b.png');
</pre>
<p>This returns the undefined value if the image data in <i>a.png</i> is the same as the image data in <i>b.png</i>. If the image data is different, it returns a readable text message describing the first difference found, for example the height is different, or row 0 of the image data is different, etc.</p>
<p>This function is used in testing this module. See also &quot;png_compare&quot;.</p> <h3>libpng_supports</h3>
<pre>    if (libpng_supports ('iTXt')) {
        print &quot;Your libpng supports international text.\n&quot;;
    }
</pre>
<p>This function returns true or false depending on whether the version of libpng which this was compiled with supports or does not support a particular facility. For the most part, these are taken directly from the C macros of libpng.</p>
<p>The possible arguments to &quot;libpng_supports&quot; are:</p>
<dl> 
<dt>16BIT</dt> 
 
<dt>ALIGNED_MEMORY</dt> 
 
<dt>ARM_NEON_API</dt> 
 
<dt>BENIGN_ERRORS</dt> 
 
<dt>BENIGN_READ_ERRORS</dt> 
 
<dt>BENIGN_WRITE_ERRORS</dt> 
 
<dt>bKGD</dt> 
<dd>Does the libpng support the &quot;bKGD&quot; chunk?</dd> 
<dt>BUILD_GRAYSCALE_PALETTE</dt> 
 
<dt>BUILTIN_BSWAP16</dt> 
 
<dt>CHECK_FOR_INVALID_INDEX</dt> 
 
<dt>cHRM</dt> 
<dd>Does the libpng support the &quot;cHRM&quot; chunk?</dd> 
<dt>cHRM_XYZ</dt> 
<dd>This is local to Image::PNG::Libpng and not a part of libpng itself. <p>It was necessary to extend libpng because the conditional compilation macro for &quot;set_cHRM_XYZ&quot; and &quot;get_cHRM_XYZ&quot;, &quot;PNG_cHRM_SUPPORTED&quot; is defined (true) for old libpngs which do not actually contain these functions.</p> </dd> 
<dt>CHUNK_CACHE_MAX</dt> 
<dd>This is local to Image::PNG::Libpng and not a part of libpng itself. <p>It was necessary to extend libpng because the conditional compilation macro for &quot;set_chunk_cache_max&quot; and &quot;get_chunk_cache_max&quot;, &quot;PNG_USER_LIMITS_SUPPORTED&quot; is defined (true) for old libpngs which do not actually contain these functions.</p> </dd> 
<dt>CHUNK_MALLOC_MAX</dt> 
<dd>This is local to Image::PNG::Libpng and not a part of libpng itself. <p>The reasons for this are identical to those for &quot;CHUNK_CACHE_MAX&quot;.</p> </dd> 
<dt>COLORSPACE</dt> 
 
<dt>CONSOLE_IO</dt> 
 
<dt>CONVERT_tIME</dt> 
<dd>This is related to two deprecated functions, &quot;png_convert_from_time_t&quot; and &quot;png_convert_from_struct_tm&quot;.</dd> 
<dt>CONVERT_tIME</dt> 
 
<dt>EASY_ACCESS</dt> 
 
<dt>ERROR_NUMBERS</dt> 
 
<dt>ERROR_TEXT</dt> 
 
<dt>eXIf</dt> 
<dd>Does the libpng support the &quot;eXIf&quot; chunk?</dd> 
<dt>FIXED_POINT</dt> 
 
<dt>FIXED_POINT_MACRO</dt> 
 
<dt>FLOATING_ARITHMETIC</dt> 
 
<dt>FLOATING_POINT</dt> 
 
<dt>FORMAT_AFIRST</dt> 
 
<dt>FORMAT_BGR</dt> 
 
<dt>gAMA</dt> 
<dd>Does the libpng support the &quot;gAMA&quot; chunk?</dd> 
<dt>GAMMA</dt> 
 
<dt>GET_PALETTE_MAX</dt> 
<dd>Does your libpng support &quot;get_palette_max&quot;?</dd> 
<dt>HANDLE_AS_UNKNOWN</dt> 
 
<dt>HANDLE_AS_UNKNOWN</dt> 
 
<dt>hIST</dt> 
<dd>Does the libpng support the &quot;hIST&quot; chunk?</dd> 
<dt>iCCP</dt> 
<dd>Does the libpng support the &quot;iCCP&quot; chunk?</dd> 
<dt>INCH_CONVERSIONS</dt> 
 
<dt>INFO_IMAGE</dt> 
 
<dt>IO_STATE</dt> 
 
<dt>iTXt</dt> 
<dd>Does the libpng support international text?</dd> 
<dt>MIPS_MSA_API</dt> 
 
<dt>MNG_FEATURES</dt> 
 
<dt>oFFs</dt> 
<dd>Does the libpng support the &quot;oFFs&quot; chunk?</dd> 
<dt>pCAL</dt> 
<dd>Does the libpng support the &quot;pCAL&quot; extension?</dd> 
<dt>PEDANTIC_WARNINGS</dt> 
 
<dt>pHYs</dt> 
<dd>Does the libpng support the &quot;pHYs&quot; chunk?</dd> 
<dt>POINTER_INDEXING</dt> 
 
<dt>POWERPC_VSX_API</dt> 
 
<dt>PROGRESSIVE_READ</dt> 
 
<dt>READ</dt> 
<dd>Can libpng read PNGs?</dd> 
<dt>READ_16_TO_8</dt> 
 
<dt>READ_ALPHA_MODE</dt> 
<dd>See &quot;set_alpha_mode&quot;.</dd> 
<dt>READ_BACKGROUND</dt> 
<dd>See &quot;set_background&quot;.</dd> 
<dt>READ_BGR</dt> 
<dd>See &quot;set_bgr&quot;.</dd> 
<dt>READ_COMPOSITE_NODIV</dt> 
 
<dt>READ_COMPRESSED_TEXT</dt> 
 
<dt>READ_EXPAND</dt> 
 
<dt>READ_EXPAND_16</dt> 
 
<dt>READ_FILLER</dt> 
 
<dt>READ_GAMMA</dt> 
<dd>See &quot;set_gamma&quot;.</dd> 
<dt>READ_GRAY_TO_RGB</dt> 
 
<dt>READ_INTERLACING</dt> 
 
<dt>READ_INT_FUNCTIONS</dt> 
 
<dt>READ_INVERT</dt> 
 
<dt>READ_INVERT_ALPHA</dt> 
 
<dt>READ_OPT_PLTE</dt> 
 
<dt>READ_PACK</dt> 
 
<dt>READ_PACKSWAP</dt> 
 
<dt>READ_QUANTIZE</dt> 
 
<dt>READ_RGB_TO_GRAY</dt> 
 
<dt>READ_SCALE_16_TO_8</dt> 
 
<dt>READ_SHIFT</dt> 
 
<dt>READ_STRIP_16_TO_8</dt> 
 
<dt>READ_STRIP_ALPHA</dt> 
 
<dt>READ_SWAP</dt> 
 
<dt>READ_SWAP_ALPHA</dt> 
 
<dt>READ_tEXt</dt> 
 
<dt>READ_TRANSFORMS</dt> 
 
<dt>READ_USER_TRANSFORM</dt> 
 
<dt>READ_zTXt</dt> 
 
<dt>SAVE_INT_32</dt> 
 
<dt>SAVE_UNKNOWN_CHUNKS</dt> 
 
<dt>sBIT</dt> 
<dd>Does the libpng support the &quot;sBIT&quot; chunk?</dd> 
<dt>sCAL</dt> 
<dd>Does the libpng support the &quot;sCAL&quot; extension? This actually tests for the presence of the &quot;get_sCAL_s&quot;/&quot;set_sCAL_s&quot; functions, so its behaviour is dependent on other factors for versions 1.2 and 1.4 of libpng.</dd> 
<dt>SEQUENTIAL_READ</dt> 
 
<dt>SETJMP</dt> 
 
<dt>SET_OPTION</dt> 
 
<dt>SET_UNKNOWN_CHUNKS</dt> 
 
<dt>SET_USER_LIMITS</dt> 
 
<dt>SIMPLIFIED_READ</dt> 
 
<dt>SIMPLIFIED_READ_AFIRST</dt> 
 
<dt>SIMPLIFIED_WRITE</dt> 
 
<dt>SIMPLIFIED_WRITE_AFIRST</dt> 
 
<dt>SIMPLIFIED_WRITE_BGR</dt> 
 
<dt>SIMPLIFIED_WRITE_STDIO</dt> 
 
<dt>sPLT</dt> 
<dd>Does the libpng support &quot;sPLT&quot; chunks?</dd> 
<dt>sRGB</dt> 
<dd>Does the libpng support the &quot;sRGB&quot; chunk?</dd> 
<dt>STDIO</dt> 
 
<dt>STORE_UNKNOWN_CHUNKS</dt> 
 
<dt>TEXT</dt> 
<dd>Does the libpng support text?</dd> 
<dt>tEXt</dt> 
<dd>Does the libpng support tEXt chunks?</dd> 
<dt>tIME</dt> 
<dd>Does the libpng support the &quot;tIME&quot; chunk?</dd> 
<dt>TIME_RFC1123</dt> 
 
<dt>tRNS</dt> 
<dd>Does the libpng support the &quot;tRNS&quot; chunk?</dd> 
<dt>UNKNOWN_CHUNKS</dt> 
<dd>Does the libpng support unknown chunks (see &quot;Private chunks&quot;)?</dd> 
<dt>USER_CHUNKS</dt> 
 
<dt>USER_LIMITS</dt> 
<dd>Does the libpng support &quot;set_user_limits&quot; and the related functions &quot;get_user_width_max&quot;, and &quot;get_user_height_max&quot;?</dd> 
<dt>USER_LIMITS</dt> 
 
<dt>USER_MEM</dt> 
 
<dt>USER_TRANSFORM_INFO</dt> 
 
<dt>USER_TRANSFORM_PTR</dt> 
 
<dt>WARNINGS</dt> 
 
<dt>WRITE</dt> 
<dd>Can libpng write pngs?</dd> 
<dt>WRITE_BGR</dt> 
 
<dt>WRITE_COMPRESSED_TEXT</dt> 
 
<dt>WRITE_CUSTOMIZE_COMPRESSION</dt> 
<dd>Does the libpng support &quot;set_compression_level&quot; and similar functions? <p>⛐🤪⚠ It's not very clear that this returns a useful value, since &quot;set_compression_level&quot; seems to be in libpngs from at least as far back as 1.5.1, and yet this macro was only added to libpng in version 1.6.13.</p> </dd> 
<dt>WRITE_CUSTOMIZE_ZTXT_COMPRESSION</dt> 
<dd>Does the libpng support &quot;set_text_compression_level&quot; and similar functions?</dd> 
<dt>WRITE_FILLER</dt> 
 
<dt>WRITE_FILTER</dt> 
 
<dt>WRITE_FLUSH</dt> 
 
<dt>WRITE_FLUSH_AFTER_IEND</dt> 
 
<dt>WRITE_INTERLACING</dt> 
 
<dt>WRITE_INT_FUNCTIONS</dt> 
 
<dt>WRITE_INVERT</dt> 
 
<dt>WRITE_INVERT_ALPHA</dt> 
 
<dt>WRITE_OPTIMIZE_CMF</dt> 
 
<dt>WRITE_PACK</dt> 
 
<dt>WRITE_PACKSWAP</dt> 
 
<dt>WRITE_SHIFT</dt> 
 
<dt>WRITE_SWAP</dt> 
 
<dt>WRITE_SWAP_ALPHA</dt> 
 
<dt>WRITE_TRANSFORMS</dt> 
 
<dt>WRITE_USER_TRANSFORM</dt> 
 
<dt>WRITE_WEIGHTED_FILTER</dt> 
 
<dt>zTXt</dt> 
<dd>Does the libpng support &quot;zTXt&quot; chunks?</dd>
</dl> <h3>png_compare</h3>
<pre>    if (png_compare ('a.png', 'b.png') == 0) {
        print &quot;The PNGs are the same.\n&quot;;
    }
</pre>
<p>This compares the image data in two PNGs and returns 0 if they contain exactly the same image data, or 1 if they contain different image data. For a more detailed comparison, see &quot;image_data_diff&quot;. This does not compare to see if the PNG files &quot;look like&quot; each other, but whether each pixel contains exactly the same values. Please see Image::Similar for a looser comparison of images.</p>
<p>This uses the &quot;expand&quot; transform of libpng to read both the images, so it is able to compare images of different color types. It compares the alpha values as well as the color pixels. See &quot;Saving bandwidth&quot; for an example of comparing an RGB and a grayscale image.</p> <h3>read_struct</h3>
<pre>    if ($png-&gt;read_struct ()) {
         warn &quot;Can't write this, use copy_png to copy it&quot;;
    }
</pre>
<p>This returns a true value if $png was created with &quot;create_read_struct&quot; or allied functions like &quot;read_from_scalar&quot;, and a false value if $png was created with &quot;create_write_struct&quot; or allied functions like &quot;copy_png&quot;.</p> <h3>set_chunk</h3>
<pre>    $png-&gt;set_chunk ('tIME', $timechunk);
</pre>
<p>Set the specified chunk. This produces a fatal error if given an &quot;IDAT&quot; (image data) chunk, use &quot;set_rows&quot; instead. This produces a fatal error if given an unknown chunk name.</p>
<p>The first argument is the chunk name and then the second argument is a scalar containing whatever the chunk requires, for example a hash reference for the &quot;tIME&quot; chunk as described under &quot;set_tIME&quot; and &quot;get_tIME&quot;.</p>
<p>This is essentially a convenience function for the benefit of &quot;copy_png&quot; which, together with &quot;get_valid&quot;, enables the PNG chunks to be copied in a loop rather than one-by-one.</p> <h3>set_image_data</h3>
<pre>    $png-&gt;set_image_data ($image_data);
</pre>
<p>Set the internal image data pointer to $image_data. $image_data should contain a pointer to memory stored as an &quot;SvIV&quot; allocated with &quot;Newx&quot; or a similar function. This transfers ownership of the memory to $png, which will free it with &quot;Safefree&quot; when $png is destroyed. Calling this function with any value does not actually change the content of the PNG image itself.</p> <h3>set_row_pointers</h3>
<pre>    $png-&gt;set_row_pointers ($row_pointers);
</pre>
<p>This sets the rows of the PNG image to $row_pointers using &quot;png_set_rows&quot;. $row_pointers must contain a pointer to memory stored as an SvIV allocated with a Perl memory allocator like &quot;Newx&quot; or a similar function. This also transfers ownership of the memory to $png, which will free it with &quot;Safefree&quot; when $png is destroyed. See also &quot;copy_row_pointers&quot;, which does the same thing except for the freeing of the memory.</p> <h3>split_alpha</h3>
<pre>    my $split = $png-&gt;split_alpha ();
    my $alpha = $split-&gt;{alpha};
    my $color = $split-&gt;{data};
</pre>
<p>Split the alpha channel away from the other data. This only works for images with color types &quot;PNG_COLOR_TYPE_RGB_ALPHA&quot; and &quot;PNG_COLOR_TYPE_GRAY_ALPHA&quot;. This is not part of the libpng API. This function was added to this module to assist the author of PDF::Builder due to problems with very slow access to PNG images using Perl.</p>
<p>To remove the alpha channel from an image, use &quot;set_background&quot;. See &quot;Setting the background&quot; for an example. You can also use the transform &quot;PNG_TRANSFORM_STRIP_ALPHA&quot; in &quot;read_png_file&quot;, or &quot;set_strip_alpha&quot;, but this may leave spurious pixel values in transparent parts of the image.</p> <h2>EXPORTS</h2>
<p>Nothing is exported by default, but all the functions in this module, including the object methods, can be exported on request. The export tag 'all' exports everything in the module:</p>

<pre>    use Image::PNG::Libpng ':all';
</pre>
<p>This includes all the methods, which can then be used with the $png argument as the first argument.</p> <h2>Differences from libpng</h2>
<p>The functions in Image::PNG::Libpng are closely based on those of libpng, with the following differences.</p> <h3>No info structure</h3>
<p>This module does not use the &quot;info&quot; structure of libpng. Almost all libpng functions require two initial arguments, a &quot;png_structp&quot; and a &quot;png_infop&quot;. However, in Image::PNG::Libpng, both the &quot;png&quot; and the &quot;info&quot; are contained in the object. People who need access to the internals of an &quot;Image::PNG::Libpng&quot; object (C programmers or XS programmers) can use &quot;get_internals&quot; to access them.</p>
<p>This module does not support the &quot;end info&quot; structure of PNGs when writing, although these are handled when reading.</p> <h3>Unused arguments omitted</h3>
<p>This module eliminates unevaluated arguments of libpng. For example, libpng requires the user to pass a pointer to a &quot;png_struct&quot; to call the libpng version number function, (see &quot;get_libpng_ver&quot;), but it actually ignores this structure. There are many similar instances of unevaluated arguments, which have all been eliminated from this module.</p>
<p>If you are interested in exactly which libpng arguments are omitted, you can find each instance in the file &quot;perl-libpng.c&quot; in the top directory of the distribution &lt;https://fastapi.metacpan.org/source/BKB/Image-PNG-Libpng-0.60/perl-libpng.c&gt; in the macro &quot;UNUSED_ZERO_ARG&quot;.</p> <h3>Useless functions omitted</h3>
<p>The functions from libpng which don't do anything have been omitted from this module.</p> <h3>Function return values are used to return values</h3>
<p>libpng is very inconsistent in its calling conventions. Some functions return results using references, and some return results using the function's return value. For example &quot;png_get_rows&quot; (see &quot;get_rows&quot;) uses the return value of the function to return an array of pointers, but &quot;png_get_PLTE&quot; (see &quot;get_PLTE&quot;) uses a pointer reference to return an array of pointers, and the return value to indicate errors.</p>
<p>Image::PNG::Libpng uses only the return value. Errors and non-existence are indicated by a return value of the undefined value.</p>
<p>Further to this, libpng's error handling is also very inconsistent. Some functions use the return value to indicate errors, and some of the functions don't indicate errors at all, but just fail silently. Even more inconsistently, some of the functions which use the return value to indicate an error use a non-zero value, and some use a zero value, to indicate an error.</p> <h3>No destructors</h3>
<p>Freeing the memory allocated by &quot;create_read_struct&quot; and &quot;create_write_struct&quot; is automatically handled by Perl.</p>
<p>Older versions of this module (pre-0.18) had functions called &quot;destroy_read_struct&quot; and &quot;destroy_write_struct&quot; corresponding to the functions with similar names in libpng. From version 0.18, these functions still exist, but they no longer do anything. The memory freeing is now handled by Perl automatically.</p> <h3>Other unimplemented parts of libpng</h3>
<p><i>Memory management functions</i></p>
<p>The management of memory for libpng objects is handled automatically by this module, and so it does not offer an interface to &quot;png_malloc&quot; and &quot;png_free&quot; or other libpng memory handling functions.</p>
<p><i>Error handling functions</i></p>
<p>This module does not offer an interface to &quot;png_error&quot; and &quot;png_get_error_ptr&quot; or any of the other error handling functions of libpng. It redirects the error and warning handlers to Perl's error stream.</p>
<p><i>Input and output manipulation functions</i></p>
<p>This module does not offer a direct interface to &quot;png_set_write_fn&quot; and &quot;png_set_read_fn&quot;. However, it is possible to use their functionality to access Perl data via &quot;read_from_scalar&quot; and &quot;write_to_scalar&quot;.</p>
<p><i>Fixed point functions</i></p>
<p>There is currently no support for the PNG fixed point functions in this Perl module, the functions with suffix &quot;_fixed&quot;.</p> <h3>List of unsupported functions</h3>
<p>The following functions from the libpng API are unsupported by this module.</p>
<dl> 
<dt>png_benign_error</dt> 
<dd>💔 See &quot;Error handling functions&quot;.</dd> 
<dt>png_build_grayscale_palette</dt> 
<dd>⛐🤪⚠ Undocumented function, but it is part of the public API. See &lt;https://github.com/glennrp/libpng/issues/353&gt;. <p>This function builds an evenly-spaced grayscale palette at a specified bit depth into a user-supplied array. It is not used elsewhere in libpng.</p> </dd> 
<dt>png_chunk_benign_error</dt> 
<dd>💔 See &quot;Error handling functions&quot;.</dd> 
<dt>png_chunk_warning</dt> 
<dd>💔 See &quot;Error handling functions&quot;.</dd> 
<dt>png_convert_from_struct_tm</dt> 
<dd>👎 Deprecated in libpng. This function related to the &quot;tIME&quot; chunk is deprecated in libpng 1.7.</dd> 
<dt>png_convert_from_time_t</dt> 
<dd>👎 Deprecated in libpng. This function related to the &quot;tIME&quot; chunk is deprecated in libpng 1.7.</dd> 
<dt>png_convert_to_rfc1123</dt> 
<dd>👎 Deprecated in libpng. This function related to the &quot;tIME&quot; chunk is deprecated in libpng 1.7.</dd> 
<dt>png_convert_to_rfc1123_buffer</dt> 
<dd>👎🐪 This function was deliberately omitted from this module because it doesn't seem useful for Perl programmers. <p>This function is related to the &quot;tIME&quot; chunk; it seems fairly superfluous with the many other ways to manipulate time strings already in Perl.</p> </dd> 
<dt>png_data_freer</dt> 
<dd>🐘 See &quot;Memory management functions&quot;.</dd> 
<dt>png_free</dt> 
<dd>🐘 See &quot;Memory management functions&quot;.</dd> 
<dt>png_free_data</dt> 
<dd>🐘 See &quot;Memory management functions&quot;.</dd> 
<dt>png_get_cHRM_XYZ_fixed</dt> 
<dd>🍓 See &quot;Fixed point functions&quot;.</dd> 
<dt>png_get_cHRM_fixed</dt> 
<dd>🍓 See &quot;Fixed point functions&quot;.</dd> 
<dt>png_get_compression_type</dt> 
<dd>🙃🤡 See &quot;Useless functions omitted&quot;. Useless function which returns 0 since there is only one type of compression.</dd> 
<dt>png_get_copyright</dt> 
<dd>👎🐪 This function was deliberately omitted from this module because it doesn't seem useful for Perl programmers. <p>This function gives you the copyright string for libpng.</p> </dd> 
<dt>png_get_current_pass_number</dt> 
 
<dt>png_get_current_row_number</dt> 
 
<dt>png_get_error_ptr</dt> 
<dd>💔 See &quot;Error handling functions&quot;.</dd> 
<dt>png_get_filter_type</dt> 
<dd>🙃🤡 See &quot;Useless functions omitted&quot;. This function returns the value of the unused field &quot;filter_type&quot; in the PNG header, which is always 0. See &quot;Unused arguments omitted&quot;.</dd> 
<dt>png_get_gAMA_fixed</dt> 
<dd>🍓 See &quot;Fixed point functions&quot;.</dd> 
<dt>png_get_header_ver</dt> 
<dd>This function was omitted from this module because it merely duplicates another function. <p>Identical to &quot;get_libpng_ver&quot;.</p> </dd> 
<dt>png_get_header_version</dt> 
<dd>This function was omitted from this module because it merely duplicates another function. <p>Identical to &quot;get_libpng_ver&quot;.</p> </dd> 
<dt>png_get_io_chunk_type</dt> 
 
<dt>png_get_io_ptr</dt> 
 
<dt>png_get_io_state</dt> 
 
<dt>png_get_mem_ptr</dt> 
 
<dt>png_get_pHYs_dpi</dt> 
 
<dt>png_get_pixel_aspect_ratio</dt> 
 
<dt>png_get_pixel_aspect_ratio_fixed</dt> 
<dd>🍓 See &quot;Fixed point functions&quot;.</dd> 
<dt>png_get_pixels_per_inch</dt> 
 
<dt>png_get_pixels_per_meter</dt> 
 
<dt>png_get_progressive_ptr</dt> 
<dd>Incremental reading of PNGs is not handled yet.</dd> 
<dt>png_get_sCAL_fixed</dt> 
<dd>🍓 See &quot;Fixed point functions&quot;.</dd> 
<dt>png_get_signature</dt> 
<dd>👎🐪 This function was deliberately omitted from this module because it doesn't seem useful for Perl programmers. <p>Returns the PNG signature of a PNG you read in.</p> </dd> 
<dt>png_get_uint_31</dt> 
<dd>👎🐪 This function was deliberately omitted from this module because it doesn't seem useful for Perl programmers. <p>This produces an error if the unsigned integer argument is too big for a 31 bit number.</p> </dd> 
<dt>png_get_user_chunk_ptr</dt> 
 
<dt>png_get_user_height_max</dt> 
 
<dt>png_get_user_transform_ptr</dt> 
 
<dt>png_get_x_offset_inches</dt> 
 
<dt>png_get_x_offset_inches_fixed</dt> 
<dd>🍓 See &quot;Fixed point functions&quot;.</dd> 
<dt>png_get_x_offset_microns</dt> 
 
<dt>png_get_x_offset_pixels</dt> 
<dd>Duplicates &quot;get_oFFs&quot;.</dd> 
<dt>png_get_x_pixels_per_inch</dt> 
 
<dt>png_get_x_pixels_per_meter</dt> 
<dd>Duplicates &quot;get_oFFs&quot;.</dd> 
<dt>png_get_y_offset_inches</dt> 
 
<dt>png_get_y_offset_inches_fixed</dt> 
<dd>🍓 See &quot;Fixed point functions&quot;.</dd> 
<dt>png_get_y_offset_microns</dt> 
 
<dt>png_get_y_offset_pixels</dt> 
<dd>Duplicates &quot;get_oFFs&quot;.</dd> 
<dt>png_get_y_pixels_per_inch</dt> 
 
<dt>png_get_y_pixels_per_meter</dt> 
<dd>Duplicates &quot;get_oFFs&quot;.</dd> 
<dt>png_handle_as_unknown</dt> 
 
<dt>png_image_begin_read_from_file</dt> 
 
<dt>png_image_begin_read_from_stdio</dt> 
 
<dt>png_image_finish_read</dt> 
 
<dt>png_image_free</dt> 
<dd>🐘 See &quot;Memory management functions&quot;.</dd> 
<dt>png_image_write_to_file</dt> 
 
<dt>png_image_write_to_memory</dt> 
<dd>🐘 See &quot;Memory management functions&quot;.</dd> 
<dt>png_image_write_to_stdio</dt> 
 
<dt>png_process_data</dt> 
 
<dt>png_process_data_pause</dt> 
 
<dt>png_process_data_skip</dt> 
 
<dt>png_progressive_combine_row</dt> 
 
<dt>png_read_row</dt> 
 
<dt>png_read_rows</dt> 
 
<dt>png_reset_zstream</dt> 
<dd>👎 Deprecated in libpng. Resets the zstream of the zlib instance used for the image data.</dd> 
<dt>png_save_int_32</dt> 
<dd>👎🐪 This function was deliberately omitted from this module because it doesn't seem useful for Perl programmers. <p>Writes a 32 bit signed number into an octet buffer. Perl programmers will probably use &quot;pack&quot; for this.</p> </dd> 
<dt>png_save_uint_16</dt> 
<dd>👎🐪 This function was deliberately omitted from this module because it doesn't seem useful for Perl programmers. <p>Writes a 16 bit number into an octet buffer. Perl programmers will probably use &quot;pack&quot; for this.</p> </dd> 
<dt>png_save_uint_32</dt> 
<dd>👎🐪 This function was deliberately omitted from this module because it doesn't seem useful for Perl programmers. <p>Writes a 32 bit unsigned number into an octet buffer. Perl programmers will probably use &quot;pack&quot; for this.</p> </dd> 
<dt>png_set_alpha_mode_fixed</dt> 
<dd>🍓 See &quot;Fixed point functions&quot;.</dd> 
<dt>png_set_background_fixed</dt> 
<dd>🍓 See &quot;Fixed point functions&quot;.</dd> 
<dt>png_set_benign_errors</dt> 
<dd>💔 See &quot;Error handling functions&quot;.</dd> 
<dt>png_set_cHRM_XYZ_fixed</dt> 
<dd>🍓 See &quot;Fixed point functions&quot;.</dd> 
<dt>png_set_cHRM_fixed</dt> 
<dd>🍓 See &quot;Fixed point functions&quot;.</dd> 
<dt>png_set_check_for_invalid_index</dt> 
 
<dt>png_set_compression_method</dt> 
<dd>🙃🤡 See &quot;Useless functions omitted&quot;. This function in libpng corresponds to the unused &quot;method&quot; parameter of zlib functions like &quot;deflateInit2&quot;. See &quot;zlib documentation&quot;. The libpng function just produces a warning if the user sets the value to anything but 8, the value of the macro &quot;Z_DEFLATED&quot;, and then lets zlib produce an error.</dd> 
<dt>png_set_crc_action</dt> 
<dd>💔 See &quot;Error handling functions&quot;.</dd> 
<dt>png_set_error_fn</dt> 
<dd>💔 See &quot;Error handling functions&quot;.</dd> 
<dt>png_set_filter_heuristics</dt> 
<dd>👎 Deprecated in libpng.</dd> 
<dt>png_set_filter_heuristics_fixed</dt> 
<dd>🍓 See &quot;Fixed point functions&quot;.</dd> 
<dt>png_set_flush</dt> 
 
<dt>png_set_gAMA_fixed</dt> 
<dd>🍓 See &quot;Fixed point functions&quot;.</dd> 
<dt>png_set_gamma_fixed</dt> 
<dd>🍓 See &quot;Fixed point functions&quot;.</dd> 
<dt>png_set_interlace_handling</dt> 
<dd>Incremental writing is not handled.</dd> 
<dt>png_set_invalid</dt> 
<dd>🐘 See &quot;Memory management functions&quot;.</dd> 
<dt>png_set_longjmp_fn</dt> 
<dd>⛐🤪⚠ Undocumented function, but it is part of the public API.</dd> 
<dt>png_set_mem_fn</dt> 
<dd>🐘 See &quot;Memory management functions&quot;.</dd> 
<dt>png_set_option</dt> 
 
<dt>png_set_progressive_read_fn</dt> 
 
<dt>png_set_read_status_fn</dt> 
 
<dt>png_set_read_user_chunk_fn</dt> 
 
<dt>png_set_read_user_transform_fn</dt> 
 
<dt>png_set_sCAL_fixed</dt> 
<dd>🍓 See &quot;Fixed point functions&quot;.</dd> 
<dt>png_set_sRGB_gAMA_and_cHRM</dt> 
 
<dt>png_set_shift</dt> 
 
<dt>png_set_sig_bytes</dt> 
<dd>👎🐪 This function was deliberately omitted from this module because it doesn't seem useful for Perl programmers.</dd> 
<dt>png_set_strip_error_numbers</dt> 
<dd>🙃🤡 See &quot;Useless functions omitted&quot;. According to the libpng manual, &quot;we never got around to actually numbering the error messages&quot;, so I assume this is not very useful.</dd> 
<dt>png_set_text_compression_method</dt> 
<dd>🙃🤡 See &quot;Useless functions omitted&quot;. Unsupported for the same reasons as &quot;png_set_compression_method&quot;.</dd> 
<dt>png_set_unknown_chunk_location</dt> 
<dd>This is related to some kind of bug in version 1.5 and previous of libpng.</dd> 
<dt>png_set_user_transform_info</dt> 
 
<dt>png_set_write_status_fn</dt> 
<dd>💔 See &quot;Error handling functions&quot;.</dd> 
<dt>png_set_write_user_transform_fn</dt> 
 
<dt>png_start_read_image</dt> 
 
<dt>png_write_chunk</dt> 
 
<dt>png_write_chunk_data</dt> 
 
<dt>png_write_chunk_end</dt> 
 
<dt>png_write_chunk_start</dt> 
 
<dt>png_write_flush</dt> 
 
<dt>png_write_info_before_PLTE</dt> 
 
<dt>png_write_row</dt> 
 
<dt>png_write_rows</dt> 
 
<dt>png_write_sig</dt> 

</dl>
<p>This is an exhaustive list of unsupported libpng API functions, extracted from the libpng source code using <i>util/api.pl</i> in this module's repository.</p> <h3>Conditional compilation and old libpng versions</h3>
<p>It is possible to compile a version of the libpng library without support for various things. For example, a libpng without support for text chunks may be created by undefining the C macro &quot;PNG_TEXT_SUPPORTED&quot;. This module supports the conditional compilation choices which we're aware of, but if you encounter problems using this module because of a conditionally-compiled libpng, then let us know and we'll add the necessary facility.</p>
<p>Currently we test this module against vanilla libpng versions 1.2.59, 1.4.22, 1.5.30, 1.6.47, and 1.6.45 before releases. There doesn't seem to have been a 1.3 or a 1.1 version of libpng. See &lt;http://www.libpng.org/pub/png/pngnews.html&gt;. Versions 1.0 and earlier of libpng are not tested against.</p>
<p>The following issues with older libpng versions may affect users of this module:</p>
<p><i>cHRM chunk</i></p>
<p>The &quot;get_cHRM_XYZ&quot; and &quot;set_cHRM_XYZ&quot; functions for the &quot;cHRM&quot; chunk are not present in pre-1.5.5 versions of libpng, but the conditional compilation macro of libpng for these newer functions is the same as for &quot;get_cHRM&quot; and &quot;set_cHRM&quot; functions, which are present on older versions of libpng. Because of this, this module includes its own protection macro, accessible via &quot;libpng_supports&quot; as &quot;cHRM_XYZ&quot;. These functions are disabled for libpng versions earlier than 1.5.5.</p>
<p><i>chunk_cache_max</i></p>
<p>The functions &quot;set_chunk_cache_max&quot; and &quot;get_chunk_cache_max&quot; are not protected by a libpng macro, so this module includes its own protection macro, accessible via &quot;libpng_supports&quot; as &quot;CHUNK_CACHE_MAX&quot;. These functions are disabled for libpng versions earlier than 1.4.0.</p>
<p><i>Compression level</i></p>
<p>Versions of libpng up to 1.5 behave erratically when &quot;set_compression_level&quot; or other &quot;set_compression_*&quot; functions are used to alter the compression of the image data. Testing of compression-related functions is disabled by this Perl module for pre-1.6.13 versions of libpng.</p>
<p><i>Compression level and zlib-ng</i></p>
<p>Some people have compiled libpng with a new version of zlib known as zlib-ng. This gives different values for compression than the original zlib. On versions of this module earlier than 0.58, this caused some unimportant but annoying test failures where this module was making exact size comparisons. See &lt;https://github.com/benkasminbullock/image-png-libpng/issues/40&gt;. As far as we know, there is no way to detect whether zlib-ng is being used from Perl, so to support the use of zlib-ng, these tests have been switched off. The disabled tests can be restored by setting the environment variable &quot;ORIGINAL_ZLIB&quot; to a true value, if you want them.</p>

<pre>    ORIGINAL_ZLIB=1 prove t/*.t
</pre>
<p><i>sCAL chunk</i></p>
<p>Support for the sCAL chunk is disabled within this module for pre-1.6 versions of libpng.</p>
<p><i>Text chunk handling</i></p>
<p>Versions of libpng up to 1.6.3 produce erratic results with &quot;iTXt&quot; (international text) chunks. Testing of text-related chunks is disabled by this Perl module for pre-1.6.13 versions of libpng.</p> <h3>Not all constants are available</h3>
<p>Some of the libpng constants are defined in <i>pnglibconf.h</i> or <i>pngconf.h</i> but Image::PNG::Const only looks at <i>png.h</i> to make its constants. Because of this, some constant values like &quot;PNG_Z_DEFAULT_COMPRESSION&quot; aren't currently available in Image::PNG::Const. This probably should be fixed to extract the constants from the other files in a future version.</p> <h2>STANDALONE SCRIPT</h2>
<p>A standalone script, pnginspect, is installed with the distribution. It prints out the contents of the chunks of the PNG file on the command line.</p> <h2>SEE ALSO</h2> <h3>The PNG specification</h3>
<p>The PNG specification &lt;http://www.w3.org/TR/PNG/&gt; (link to W3 consortium) explains the details of the PNG format.</p>
<p><i>PNG The Definitive Guide by Greg Roelofs</i></p>
<p>The book &quot;PNG - The Definitive Guide&quot; by Greg Roelofs, published in 1999 by O'Reilly is available online at &lt;http://www.faqs.org/docs/png/&gt; or &lt;http://www.libpng.org/pub/png/book/&gt;.</p> <h3>The libpng documentation</h3>
<dl> 
<dt>Official documentation</dt> 
<dd>The starting point is the plain text libpng manual at &lt;http://libpng.org/pub/png/libpng-manual.txt&gt; and the manual page libpng.3, which you can read using &quot;man 3 libpng&quot;. <p>⛐🤪⚠ The documentation which comes with libpng is rather sketchy. See &quot;Differences from libpng&quot;. It doesn't contain full specifications (prototypes, return values) for all of the functions in the library. For programming in C using libpng, look at the header file <i>png.h</i>. In some cases, you need to look at the source code of the library.</p> </dd> 
<dt>Other documentation</dt> 
<dd>There is a collection of function definitions under the title &quot;Interface Definitions for libpng12&quot; at &lt;https://refspecs.linuxbase.org/LSB_4.0.0/LSB-Desktop-generic/LSB-Desktop-generic/libpng12man.html&gt; as part of the &quot;Linux Standard Base Desktop Specification&quot;. These contain extensive information on the prototypes and return values for the libpng routines, something which is often only available elsewhere by actually looking at the libpng source code. These pages are usually the first hits on search engines if you search for a function name in libpng.</dd>
</dl> <h3>zlib documentation</h3>
<p>See &lt;https://zlib.net/manual.html&gt; for the zlib documentation.</p> <h3>Other Perl modules on CPAN</h3>
<p>These other modules may also be useful.</p>
<dl> 
<dt>Alien::PNG</dt> 
<dd>Alien::PNG claims to be a way of &quot;building, finding and using PNG binaries&quot;. It may help in installing libpng. We didn't use it as a dependency for this module because it seems not to work in batch mode, but stop and prompt the user. We're interested in hearing feedback from users whether this works or not on various platforms.</dd> 
<dt>Imager</dt> 
<dd>Imager, Imager::Files and &quot;Imager::Files::PNG&quot; contain support for reading and writing PNGs via libpng, as well as support for reading and writing various other kinds of image files, changing the images, converting, and more.</dd> 
<dt>Image::ExifTool</dt> 
<dd>Image::ExifTool is a pure Perl (doesn't require a C compiler) solution for accessing the text segments of images. It supports PNG text segments.</dd> 
<dt>Image::Info</dt> 
<dd>Image::Info gets information out of images. It supports PNG and is written in pure Perl, so it doesn't require a C compiler. As well as basics such as height, width, and colour type, it can get text chunks, modification time, palette, gamma (gAMA chunk), resolution (pHYs chunk), and significant bits (sBIT chunk). At the time of writing (version 1.31) it doesn't support other chunks.</dd> 
<dt>Image::PNG::Rewriter</dt> 
<dd>Image::PNG::Rewriter is a utility for unpacking and recompressing the IDAT (image data) part of a PNG image. The main purpose seems to be to recompress the image data with the module author's other module Compress::Deflate7. At the time of writing, that only works with Perl versions 5.12 or later.</dd> 
<dt>Image::Pngslimmer</dt> 
<dd>Image::Pngslimmer reduces the size of dynamically created PNG images. It's very, very slow at reading PNG data, but seems to work OK.</dd> 
<dt>Image::PNG::Write::BW</dt> 
<dd>Image::PNG::Write::BW writes black and white PNGs from strings.</dd> 
<dt>Image::Size</dt> 
<dd>If you only need to read the sizes of images, Image::Size works with PNG and other image formats.</dd>
</dl> <h2>AUTHOR</h2>
<p>Ben Bullock, &lt;benkasminbullock@gmail.com&gt;</p> <h2>COPYRIGHT &amp; LICENCE</h2>
<p>This package and associated files are copyright (C) 2011-2026 Ben Bullock.</p>
<p>You can use, copy, modify and redistribute this package and associated files under the Perl Artistic Licence or the GNU General Public Licence.</p>
