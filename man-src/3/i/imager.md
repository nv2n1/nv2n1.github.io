---
title: "Imager(3)"
name: "imager"
section: "3"
letter: "i"
url: "/docs/linux/man/3-imager/"
description: "Imager – Perl extension for Generating 24 bit Images"
---

<p>Imager – Perl extension for Generating 24 bit Images</p> <h2>SYNOPSIS</h2>
<pre><code>  # Thumbnail example
  #!/usr/bin/perl -w
  use strict;
  use Imager;
  die "Usage: thumbmake.pl filename\n" if !-f $ARGV[0];
  my $file = shift;
  my $format;
  # see Imager::Files for information on the read() method
  my $img = Imager-&gt;new(file=&gt;$file)
    or die Imager-&gt;errstr();
  $file =~ s/\.[^.]*$//;
  # Create smaller version
  # documented in Imager::Transformations
  my $thumb = $img-&gt;scale(scalefactor=&gt;.3);
  # Autostretch individual channels
  $thumb-&gt;filter(type=&gt;'autolevels');
  # try to save in one of these formats
  SAVE:
  for $format ( qw( png gif jpeg tiff ppm ) ) {
    # Check if given format is supported
    if ($Imager::formats{$format}) {
      $file.="_low.$format";
      print "Storing image as: $file\n";
      # documented in Imager::Files
      $thumb-&gt;write(file=&gt;$file) or
        die $thumb-&gt;errstr;
      last SAVE;
    }
  }</code></pre><h2>DESCRIPTION</h2>
<p>Imager is a module for creating and altering images. It can read and write various image formats, draw primitive shapes like lines,and polygons, blend multiple images together in various ways, scale, crop, render text and more.</p> <h3>Overview of documentation</h3>
<ul> <li>Imager - This document - Synopsis, Example, Table of Contents and Overview.</li> <li>Imager::Install - installation notes for Imager.</li> <li>Imager::Tutorial - a brief introduction to Imager.</li> <li>Imager::Cookbook - how to do various things with Imager.</li> <li>Imager::ImageTypes - Basics of constructing image objects with new(): Direct type/virtual images, RGB(A)/paletted images, 8/16/double bits/channel, color maps, channel masks, image tags, color quantization. Also discusses basic image information methods.</li> <li>Imager::Files - IO interaction, reading/writing images, format specific tags.</li> <li>Imager::Draw - Drawing Primitives, lines, boxes, circles, arcs, flood fill.</li> <li>Imager::Color - Color specification.</li> <li>Imager::Fill - Fill pattern specification.</li> <li>Imager::Font - General font rendering, bounding boxes and font metrics.</li> <li>Imager::Transformations - Copying, scaling, cropping, flipping, blending, pasting, convert and map.</li> <li>Imager::Engines - Programmable transformations through transform(), transform2() and matrix_transform().</li> <li>Imager::Filters - Filters, sharpen, blur, noise, convolve etc. and filter plug-ins.</li> <li>Imager::Expr - Expressions for evaluation engine used by <b>transform2()</b>.</li> <li>Imager::Matrix2d - Helper class for affine transformations.</li> <li>Imager::Fountain - Helper for making gradient profiles.</li> <li>Imager::IO - Imager I/O abstraction.</li> <li>Imager::API - using Imager's C API</li> <li>Imager::APIRef - API function reference</li> <li>Imager::Inline - using Imager's C API from Inline::C</li> <li>Imager::ExtUtils - tools to get access to Imager's C API.</li> <li>Imager::Security - brief security notes.</li> <li>Imager::Threads - brief information on working with threads.</li>
</ul> <h3>Basic Overview</h3>
<p>An Image object is created with &quot;$img = Imager-&gt;new()&quot;. Examples:</p>

<pre>  $img=Imager-&gt;new();                         # create empty image
  $img-&gt;read(file=&gt;'lena.png',type=&gt;'png') or # read image from file
     die $img-&gt;errstr();                      # give an explanation
                                              # if something failed
</pre>
<p>or if you want to create an empty image:</p>

<pre>  $img=Imager-&gt;new(xsize=&gt;400,ysize=&gt;300,channels=&gt;4);
</pre>
<p>This example creates a completely black image of width 400 and height 300 and 4 channels.</p> <h2>ERROR HANDLING</h2>
<p>In general a method will return false when it fails, if it does use the errstr() method to find out why:</p>
<dl> 
<dt><b>errstr()</b></dt> 
<dd>Returns the last error message in that context. <p>If the last error you received was from calling an object method, such as read, call <b>errstr()</b> as an object method to find out why:</p>  <pre>  my $image = Imager-&gt;new;
  $image-&gt;read(file =&gt; 'somefile.gif')
     or die $image-&gt;errstr;
    </pre> <p>If it was a class method then call <b>errstr()</b> as a class method:</p>  <pre>  my @imgs = Imager-&gt;read_multi(file =&gt; 'somefile.gif')
    or die Imager-&gt;errstr;
    </pre> <p>Note that in some cases object methods are implemented in terms of class methods so a failing object method may set both.</p> </dd>
</dl>
<p>The &quot;Imager-&gt;new&quot; method is described in detail in Imager::ImageTypes.</p> <h2>METHOD INDEX</h2>
<p>Where to find information on methods for Imager class objects.</p>
<p><b>addcolors()</b> - &quot;<b>addcolors()</b>&quot; in Imager::ImageTypes - add colors to a paletted image</p>
<p><b>add_file_magic()</b> - &quot;<b>add_file_magic()</b>&quot; in Imager::Files - add magic to Imager's file type detector.</p>
<p><b>addtag()</b> - &quot;<b>addtag()</b>&quot; in Imager::ImageTypes - add image tags</p>
<p><b>add_type_extensions()</b> - &quot;<b>add_file_magic()</b>&quot; in Imager::Files - add magic for new image file types.</p>
<p>&quot;add_type_extensions($type, $ext, ...)&quot; in Imager::Files - add extensions for new image file types.</p>
<p><b>align_string()</b> - &quot;<b>align_string()</b>&quot; in Imager::Draw - draw text aligned on a point</p>
<p><b>alphachannel()</b> - &quot;<b>alphachannel()</b>&quot; in Imager::ImageTypes - return the channel index of the alpha channel (if any).</p>
<p><b>arc()</b> - &quot;<b>arc()</b>&quot; in Imager::Draw - draw a filled arc</p>
<p><b>bits()</b> - &quot;<b>bits()</b>&quot; in Imager::ImageTypes - number of bits per sample for the image</p>
<p><b>box()</b> - &quot;<b>box()</b>&quot; in Imager::Draw - draw a filled or outline box.</p>
<p><b>check_file_limits()</b> - &quot;<b>check_file_limits()</b>&quot; in Imager::Files</p>
<p><b>circle()</b> - &quot;<b>circle()</b>&quot; in Imager::Draw - draw a filled circle</p>
<p><b>close_log()</b> - &quot;<b>close_log()</b>&quot; in Imager::ImageTypes - close the Imager debugging log.</p>
<p><b>colorchannels()</b> - &quot;<b>colorchannels()</b>&quot; in Imager::ImageTypes - the number of channels used for color.</p>
<p><b>colorcount()</b> - &quot;<b>colorcount()</b>&quot; in Imager::ImageTypes - the number of colors in an image's palette (paletted images only)</p>
<p><b>colormodel()</b> - &quot;<b>colorcount()</b>&quot; in Imager::ImageTypes - how color is represented.</p>
<p><b>combine()</b> - &quot;<b>combine()</b>&quot; in Imager::Transformations - combine channels from one or more images.</p>
<p><b>combines()</b> - &quot;<b>combines()</b>&quot; in Imager::Draw - return a list of the different combine type keywords</p>
<p><b>compose()</b> - &quot;<b>compose()</b>&quot; in Imager::Transformations - compose one image over another.</p>
<p><b>convert()</b> - &quot;<b>convert()</b>&quot; in Imager::Transformations - transform the color space</p>
<p><b>copy()</b> - &quot;<b>copy()</b>&quot; in Imager::Transformations - make a duplicate of an image</p>
<p><b>crop()</b> - &quot;<b>crop()</b>&quot; in Imager::Transformations - extract part of an image</p>
<p><b>def_guess_type()</b> - &quot;<b>def_guess_type()</b>&quot; in Imager::Files - default function used to guess the output file format based on the output file name</p>
<p><b>deltag()</b> - &quot;<b>deltag()</b>&quot; in Imager::ImageTypes - delete image tags</p>
<p><b>difference()</b> - &quot;<b>difference()</b>&quot; in Imager::Filters - produce a difference images from two input images.</p>
<p><b>errstr()</b> - &quot;<b>errstr()</b>&quot; - the error from the last failed operation.</p>
<p><b>filter()</b> - &quot;<b>filter()</b>&quot; in Imager::Filters - image filtering</p>
<p><b>findcolor()</b> - &quot;<b>findcolor()</b>&quot; in Imager::ImageTypes - search the image palette, if it has one</p>
<p><b>flip()</b> - &quot;<b>flip()</b>&quot; in Imager::Transformations - flip an image, vertically, horizontally</p>
<p><b>flood_fill()</b> - &quot;<b>flood_fill()</b>&quot; in Imager::Draw - fill an enclosed or same color area</p>
<p><b>getchannels()</b> - &quot;<b>getchannels()</b>&quot; in Imager::ImageTypes - the number of samples per pixel for an image</p>
<p><b>getcolorcount()</b> - &quot;<b>getcolorcount()</b>&quot; in Imager::ImageTypes - the number of different colors used by an image (works for direct color images)</p>
<p><b>getcolors()</b> - &quot;<b>getcolors()</b>&quot; in Imager::ImageTypes - get colors from the image palette, if it has one</p>
<p><b>getcolorusage()</b> - &quot;<b>getcolorusage()</b>&quot; in Imager::ImageTypes</p>
<p><b>getcolorusagehash()</b> - &quot;<b>getcolorusagehash()</b>&quot; in Imager::ImageTypes</p>
<p><b>get_file_limits()</b> - &quot;<b>get_file_limits()</b>&quot; in Imager::Files</p>
<p><b>getheight()</b> - &quot;<b>getheight()</b>&quot; in Imager::ImageTypes - height of the image in pixels</p>
<p><b>getmask()</b> - &quot;<b>getmask()</b>&quot; in Imager::ImageTypes - write mask for the image</p>
<p><b>getpixel()</b> - &quot;<b>getpixel()</b>&quot; in Imager::Draw - retrieve one or more pixel colors</p>
<p><b>getsamples()</b> - &quot;<b>getsamples()</b>&quot; in Imager::Draw - retrieve samples from a row or partial row of pixels.</p>
<p><b>getscanline()</b> - &quot;<b>getscanline()</b>&quot; in Imager::Draw - retrieve colors for a row or partial row of pixels.</p>
<p><b>getwidth()</b> - &quot;<b>getwidth()</b>&quot; in Imager::ImageTypes - width of the image in pixels.</p>
<p><b>img_set()</b> - &quot;<b>img_set()</b>&quot; in Imager::ImageTypes - re-use an Imager object for a new image.</p>
<p><b>init()</b> - &quot;<b>init()</b>&quot; in Imager::ImageTypes</p>
<p><b>is_bilevel()</b> - &quot;<b>is_bilevel()</b>&quot; in Imager::ImageTypes - returns whether image write functions should write the image in their bilevel (blank and white, no gray levels) format</p>
<p><b>is_logging()</b> - &quot;<b>is_logging()</b>&quot; in Imager::ImageTypes - test if the debug log is active.</p>
<p><b>line()</b> - &quot;<b>line()</b>&quot; in Imager::Draw - draw an interval</p>
<p><b>load_plugin()</b> - &quot;<b>load_plugin()</b>&quot; in Imager::Filters</p>
<p><b>log()</b> - &quot;<b>log()</b>&quot; in Imager::ImageTypes - send a message to the debugging log.</p>
<p><b>make_palette()</b> - &quot;<b>make_palette()</b>&quot; in Imager::ImageTypes - produce a color palette from one or more input images.</p>
<p><b>map()</b> - &quot;<b>map()</b>&quot; in Imager::Transformations - remap color channel values</p>
<p><b>masked()</b> - &quot;<b>masked()</b>&quot; in Imager::ImageTypes - make a masked image</p>
<p><b>matrix_transform()</b> - &quot;<b>matrix_transform()</b>&quot; in Imager::Engines</p>
<p><b>maxcolors()</b> - &quot;<b>maxcolors()</b>&quot; in Imager::ImageTypes</p>
<p><b>NC()</b> - &quot;<b>NC()</b>&quot; in Imager::Handy</p>
<p><b>NCF()</b> - &quot;<b>NCF()</b>&quot; in Imager::Handy</p>
<p><b>new()</b> - &quot;<b>new()</b>&quot; in Imager::ImageTypes</p>
<p><b>newcolor()</b> - &quot;<b>newcolor()</b>&quot; in Imager::Handy</p>
<p><b>newcolour()</b> - &quot;<b>newcolour()</b>&quot; in Imager::Handy</p>
<p><b>newfont()</b> - &quot;<b>newfont()</b>&quot; in Imager::Handy</p>
<p><b>NF()</b> - &quot;<b>NF()</b>&quot; in Imager::Handy</p>
<p><b>open()</b> - &quot;<b>read()</b>&quot; in Imager::Files - an alias for <b>read()</b></p>
<p><b>open_log()</b> - &quot;<b>open_log()</b>&quot; in Imager::ImageTypes - open the debug log.</p>
<p><b>parseiptc()</b> - &quot;<b>parseiptc()</b>&quot; in Imager::Files - parse IPTC data from a JPEG image</p>
<p><b>paste()</b> - &quot;<b>paste()</b>&quot; in Imager::Transformations - draw an image onto an image</p>
<p><b>polygon()</b> - &quot;<b>polygon()</b>&quot; in Imager::Draw</p>
<p><b>polyline()</b> - &quot;<b>polyline()</b>&quot; in Imager::Draw</p>
<p><b>polypolygon()</b> - &quot;<b>polypolygon()</b>&quot; in Imager::Draw</p>
<p><b>preload()</b> - &quot;<b>preload()</b>&quot; in Imager::Files</p>
<p><b>read()</b> - &quot;<b>read()</b>&quot; in Imager::Files - read a single image from an image file</p>
<p><b>read_multi()</b> - &quot;<b>read_multi()</b>&quot; in Imager::Files - read multiple images from an image file</p>
<p><b>read_types()</b> - &quot;<b>read_types()</b>&quot; in Imager::Files - list image types Imager can read.</p>
<p><b>register_filter()</b> - &quot;<b>register_filter()</b>&quot; in Imager::Filters</p>
<p><b>register_reader()</b> - &quot;<b>register_reader()</b>&quot; in Imager::Files</p>
<p><b>register_writer()</b> - &quot;<b>register_writer()</b>&quot; in Imager::Files</p>
<p><b>rgb_difference()</b> - &quot;<b>rgb_difference()</b>&quot; in Imager::Filters - produce a difference images from two input images.</p>
<p><b>rotate()</b> - &quot;<b>rotate()</b>&quot; in Imager::Transformations</p>
<p><b>rubthrough()</b> - &quot;<b>rubthrough()</b>&quot; in Imager::Transformations - draw an image onto an image and use the alpha channel</p>
<p><b>scale()</b> - &quot;<b>scale()</b>&quot; in Imager::Transformations</p>
<p><b>scale_calculate()</b> - &quot;<b>scale_calculate()</b>&quot; in Imager::Transformations</p>
<p><b>scaleX()</b> - &quot;<b>scaleX()</b>&quot; in Imager::Transformations</p>
<p><b>scaleY()</b> - &quot;<b>scaleY()</b>&quot; in Imager::Transformations</p>
<p><b>setcolors()</b> - &quot;<b>setcolors()</b>&quot; in Imager::ImageTypes - set palette colors in a paletted image</p>
<p><b>set_file_limits()</b> - &quot;<b>set_file_limits()</b>&quot; in Imager::Files</p>
<p><b>setmask()</b> - &quot;<b>setmask()</b>&quot; in Imager::ImageTypes</p>
<p><b>setpixel()</b> - &quot;<b>setpixel()</b>&quot; in Imager::Draw</p>
<p><b>setsamples()</b> - &quot;<b>setsamples()</b>&quot; in Imager::Draw</p>
<p><b>setscanline()</b> - &quot;<b>setscanline()</b>&quot; in Imager::Draw</p>
<p><b>settag()</b> - &quot;<b>settag()</b>&quot; in Imager::ImageTypes</p>
<p><b>string()</b> - &quot;<b>string()</b>&quot; in Imager::Draw - draw text on an image</p>
<p><b>tags()</b> - &quot;<b>tags()</b>&quot; in Imager::ImageTypes - fetch image tags</p>
<p><b>to_paletted()</b> - &quot;<b>to_paletted()</b>&quot; in Imager::ImageTypes</p>
<p><b>to_rgb16()</b> - &quot;<b>to_rgb16()</b>&quot; in Imager::ImageTypes</p>
<p><b>to_rgb8()</b> - &quot;<b>to_rgb8()</b>&quot; in Imager::ImageTypes</p>
<p><b>to_rgb_double()</b> - &quot;<b>to_rgb_double()</b>&quot; in Imager::ImageTypes - convert to double per sample image.</p>
<p><b>transform()</b> - &quot;<b>transform()</b>&quot; in Imager::Engines</p>
<p><b>transform2()</b> - &quot;<b>transform2()</b>&quot; in Imager::Engines</p>
<p><b>trim()</b> - &quot;<b>trim()</b>&quot; in Imager::Transformations - return a cropped image based on border transparency or border colors.</p>
<p><b>trim_rect()</b> - &quot;<b>trim_rect()</b>&quot; in Imager::Transformations - return how much <b>trim()</b> would remove.</p>
<p><b>type()</b> - &quot;<b>type()</b>&quot; in Imager::ImageTypes - type of image (direct vs paletted)</p>
<p><b>unload_plugin()</b> - &quot;<b>unload_plugin()</b>&quot; in Imager::Filters</p>
<p><b>virtual()</b> - &quot;<b>virtual()</b>&quot; in Imager::ImageTypes - whether the image has it's own data</p>
<p><b>write()</b> - &quot;<b>write()</b>&quot; in Imager::Files - write an image to a file</p>
<p><b>write_multi()</b> - &quot;<b>write_multi()</b>&quot; in Imager::Files - write multiple image to an image file.</p>
<p><b>write_types()</b> - &quot;<b>read_types()</b>&quot; in Imager::Files - list image types Imager can write.</p> <h2>CONCEPT INDEX</h2>
<p>animated GIF - &quot;Writing an animated GIF&quot; in Imager::Files</p>
<p>aspect ratio - &quot;i_xres&quot;, &quot;i_yres&quot;, &quot;i_aspect_only&quot; in &quot;Common Tags&quot; in Imager::ImageTypes.</p>
<p>blend - alpha blending one image onto another &quot;<b>rubthrough()</b>&quot; in Imager::Transformations</p>
<p>blur - &quot;&quot;gaussian&quot;&quot; in Imager::Filters, &quot;&quot;conv&quot;&quot; in Imager::Filters</p>
<p>boxes, drawing - &quot;<b>box()</b>&quot; in Imager::Draw</p>
<p>changes between image - &quot;Image Difference&quot; in Imager::Filters</p>
<p>channels, combine into one image - &quot;<b>combine()</b>&quot; in Imager::Transformations</p>
<p>color - Imager::Color</p>
<p>color names - Imager::Color, Imager::Color::Table</p>
<p>combine modes - &quot;Combine Types&quot; in Imager::Draw</p>
<p>compare images - &quot;Image Difference&quot; in Imager::Filters</p>
<p>contrast - &quot;&quot;contrast&quot;&quot; in Imager::Filters, &quot;&quot;autolevels&quot;&quot; in Imager::Filters</p>
<p>convolution - &quot;&quot;conv&quot;&quot; in Imager::Filters</p>
<p>cropping - &quot;<b>crop()</b>&quot; in Imager::Transformations, &quot;<b>trim()</b>&quot; in Imager::Transformations</p>
<p>CUR files - &quot;ICO (Microsoft Windows Icon) and CUR (Microsoft Windows Cursor)&quot; in Imager::Files</p>
<p>&quot;diff&quot; images - &quot;Image Difference&quot; in Imager::Filters</p>
<p>dpi - &quot;i_xres&quot;, &quot;i_yres&quot; in &quot;Common Tags&quot; in Imager::ImageTypes, &quot;Image spatial resolution&quot; in Imager::Cookbook</p>
<p>drawing boxes - &quot;<b>box()</b>&quot; in Imager::Draw</p>
<p>drawing lines - &quot;<b>line()</b>&quot; in Imager::Draw</p>
<p>drawing text - &quot;<b>string()</b>&quot; in Imager::Draw, &quot;<b>align_string()</b>&quot; in Imager::Draw</p>
<p>error message - &quot;ERROR HANDLING&quot;</p>
<p>files, font - Imager::Font</p>
<p>files, image - Imager::Files</p>
<p>filling, types of fill - Imager::Fill</p>
<p>filling, boxes - &quot;<b>box()</b>&quot; in Imager::Draw</p>
<p>filling, flood fill - &quot;<b>flood_fill()</b>&quot; in Imager::Draw</p>
<p>flood fill - &quot;<b>flood_fill()</b>&quot; in Imager::Draw</p>
<p>fonts - Imager::Font</p>
<p>fonts, drawing with - &quot;<b>string()</b>&quot; in Imager::Draw, &quot;<b>align_string()</b>&quot; in Imager::Draw, Imager::Font::Wrap</p>
<p>fonts, metrics - &quot;<b>bounding_box()</b>&quot; in Imager::Font, Imager::Font::BBox</p>
<p>fonts, multiple master - &quot;MULTIPLE MASTER FONTS&quot; in Imager::Font</p>
<p>fountain fill - &quot;Fountain fills&quot; in Imager::Fill, &quot;&quot;fountain&quot;&quot; in Imager::Filters, Imager::Fountain, &quot;&quot;gradgen&quot;&quot; in Imager::Filters</p>
<p>GIF files - &quot;GIF&quot; in Imager::Files</p>
<p>GIF files, animated - &quot;Writing an animated GIF&quot; in Imager::Files</p>
<p>gradient fill - &quot;Fountain fills&quot; in Imager::Fill, &quot;&quot;fountain&quot;&quot; in Imager::Filters, Imager::Fountain, &quot;&quot;gradgen&quot;&quot; in Imager::Filters</p>
<p>gray scale, convert image to - &quot;<b>convert()</b>&quot; in Imager::Transformations</p>
<p>gaussian blur - &quot;&quot;gaussian&quot;&quot; in Imager::Filters, &quot;&quot;gaussian2&quot;&quot; in Imager::Filters</p>
<p>hatch fills - &quot;Hatched fills&quot; in Imager::Fill</p>
<p>ICO files - &quot;ICO (Microsoft Windows Icon) and CUR (Microsoft Windows Cursor)&quot; in Imager::Files</p>
<p>invert image - &quot;&quot;hardinvert&quot;&quot; in Imager::Filters, &quot;&quot;hardinvertall&quot;&quot; in Imager::Filters</p>
<p>JPEG - &quot;JPEG&quot; in Imager::Files</p>
<p>limiting image sizes - &quot;Limiting the sizes of images you read&quot; in Imager::Files</p>
<p>lines, drawing - &quot;<b>line()</b>&quot; in Imager::Draw</p>
<p>matrix - Imager::Matrix2d, &quot;Matrix Transformations&quot; in Imager::Engines, &quot;<b>transform()</b>&quot; in Imager::Font</p>
<p>metadata, image - &quot;Tags&quot; in Imager::ImageTypes, Image::ExifTool</p>
<p>mosaic - &quot;&quot;mosaic&quot;&quot; in Imager::Filters</p>
<p>noise, filter - &quot;&quot;noise&quot;&quot; in Imager::Filters</p>
<p>noise, rendered - &quot;&quot;turbnoise&quot;&quot; in Imager::Filters, &quot;&quot;radnoise&quot;&quot; in Imager::Filters</p>
<p>paste - &quot;<b>paste()</b>&quot; in Imager::Transformations, &quot;<b>rubthrough()</b>&quot; in Imager::Transformations</p>
<p>pseudo-color image - &quot;<b>to_paletted()</b>&quot; in Imager::ImageTypes, &quot;<b>new()</b>&quot; in Imager::ImageTypes</p>
<p>posterize - &quot;&quot;postlevels&quot;&quot; in Imager::Filters</p>
<p>PNG files - Imager::Files, &quot;PNG&quot; in Imager::Files</p>
<p>PNM - &quot;PNM (Portable aNy Map)&quot; in Imager::Files</p>
<p>rectangles, drawing - &quot;<b>box()</b>&quot; in Imager::Draw</p>
<p>resizing an image - &quot;<b>scale()</b>&quot; in Imager::Transformations, &quot;<b>crop()</b>&quot; in Imager::Transformations</p>
<p>RGB (SGI) files - &quot;SGI (RGB, BW)&quot; in Imager::Files</p>
<p>saving an image - Imager::Files</p>
<p>scaling - &quot;<b>scale()</b>&quot; in Imager::Transformations</p>
<p>security - Imager::Security</p>
<p>SGI files - &quot;SGI (RGB, BW)&quot; in Imager::Files</p>
<p>sharpen - &quot;&quot;unsharpmask&quot;&quot; in Imager::Filters, &quot;&quot;conv&quot;&quot; in Imager::Filters</p>
<p>size, image - &quot;<b>getwidth()</b>&quot; in Imager::ImageTypes, &quot;<b>getheight()</b>&quot; in Imager::ImageTypes</p>
<p>size, text - &quot;<b>bounding_box()</b>&quot; in Imager::Font</p>
<p>tags, image metadata - &quot;Tags&quot; in Imager::ImageTypes</p>
<p>text, drawing - &quot;<b>string()</b>&quot; in Imager::Draw, &quot;<b>align_string()</b>&quot; in Imager::Draw, Imager::Font::Wrap</p>
<p>text, wrapping text in an area - Imager::Font::Wrap</p>
<p>text, measuring - &quot;<b>bounding_box()</b>&quot; in Imager::Font, Imager::Font::BBox</p>
<p>threads - Imager::Threads</p>
<p>tiles, color - &quot;&quot;mosaic&quot;&quot; in Imager::Filters</p>
<p>transparent images - Imager::ImageTypes, &quot;Transparent PNG&quot; in Imager::Cookbook</p>
<p>unsharp mask - &quot;&quot;unsharpmask&quot;&quot; in Imager::Filters</p>
<p>watermark - &quot;&quot;watermark&quot;&quot; in Imager::Filters</p>
<p>writing an image to a file - Imager::Files</p> <h2>SUPPORT</h2>
<p>The best place to get help with Imager is the mailing list.</p>
<p>To subscribe send a message with &quot;subscribe&quot; in the body to:</p>

<pre>   imager-devel+request@molar.is
</pre>
<p>or use the form at:</p>

<p>&lt;http://www.molar.is/en/lists/imager-devel/&gt;</p>
<p>where you can also find the mailing list archive.</p>
<p>You can report bugs either via github at:</p>

<p>&lt;https://github.com/tonycoz/imager/issues&gt;</p>
<p>or at:</p>

<p>&lt;https://rt.cpan.org/NoAuth/ReportBug.html?Queue=Imager&gt;</p>
<p>or by sending an email to:</p>

<p>bug-Imager@rt.cpan.org</p>
<p>Please remember to include the versions of Imager, perl, supporting libraries, and any relevant code. If you have specific images that cause the problems, please include those too.</p> <h2>CONTRIBUTING TO IMAGER</h2> <h3>Feedback</h3>
<p>I like feedback.</p>
<p>You can send email to the maintainer below.</p>
<p>If you send me a bug report via email, it will be copied to Request Tracker.</p> <h3>Patches</h3>
<p>I accept patches, preferably against the master branch in git. Please include an explanation of the reason for why the patch is needed or useful.</p>
<p>Your patch should include regression tests where possible, otherwise it will be delayed until I get a chance to write them.</p>
<p>To browse Imager's git repository:</p>

<pre>  https://github.com/tonycoz/imager.git
</pre>
<p>To clone:</p>

<pre>  git clone git://github.com/tonycoz/imager.git
</pre>
<p>Or you can create a fork as usual on github and submit a github pull request.</p>
<p>Patches can either be submitted as a github pull request or by using &quot;git format-patch&quot;, for example, if you made your changes in a branch from master you might do:</p>

<pre>  git format-patch -k --stdout master &gt;my-patch.txt
</pre>
<p>and then attach that to your bug report, either by adding it as an attachment in your email client, or by using the Request Tracker attachment mechanism.</p> <h2>AUTHOR</h2>
<p>Tony Cook &lt;tonyc@cpan.org&gt; is the current maintainer for Imager.</p>
<p>Arnar M. Hrafnkelsson is the original author of Imager.</p>
<p>Many others have contributed to Imager, please see the &quot;README&quot; for a complete list.</p> <h2>LICENSE</h2>
<p>Imager is licensed under the same terms as perl itself.</p>
<p>A test font, generated by the Debian packaged Fontforge, <i>FT2/fontfiles/MMOne.pfb</i>, contains a Postscript operator definition copyrighted by Adobe. See <i>adobe.txt</i> in the source for license information.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-perl/">perl</a>(1), Imager::ImageTypes(3), Imager::Files(3), Imager::Draw(3), Imager::<a href="/docs/linux/man/3-color/">Color</a>(3), Imager::Fill(3), Imager::<a href="/docs/linux/man/3-font/">Font</a>(3), Imager::Transformations(3), Imager::Engines(3), Imager::Filters(3), Imager::<a href="/docs/linux/man/3-expr/">Expr</a>(3), Imager::Matrix2d(3), Imager::Fountain(3)</p>
<p>&lt;http://imager.perl.org/&gt;</p>
<p>Affix::Infix2Postfix(3), Parse::RecDescent(3)</p>
<p>Other perl imaging modules include:</p>
<p><a href="/docs/linux/man/3-gd/">GD</a>(3), Image::Magick(3), Graphics::Magick &lt;http://www.graphicsmagick.org/perl.html&gt;(3), Prima::Image, IPA.</p>
<p>For manipulating image metadata see Image::ExifTool.</p>
<p>If you're trying to use Imager for array processing, you should probably using PDL.</p>
