---
title: "PDL::IO::Pic(3)"
name: "pdl-io-pic"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdl-io-pic/"
description: "PDL::IO::Pic – image I/O for PDL"
---

<p>PDL::IO::Pic -- image I/O for PDL</p> <h2>DESCRIPTION</h2>
<p>This package implements I/O for a number of popular image formats by exploiting the xxxtopnm and pnmtoxxx converters from the netpbm package (which is based on the original pbmplus by Jef Poskanzer).</p>
<p>Netpbm is available at ftp://wuarchive.wustl.edu/graphics/graphics/packages/NetPBM/ Pbmplus (on which netpbm is based) might work as well, I haven't tried it. If you want to read/write JPEG images you additionally need the two converters cjpeg/djpeg which come with the libjpeg distribution (the &quot;official&quot; archive site for this software is &lt;ftp://ftp.uu.net/graphics/jpeg&gt;).</p>
<p>Image I/O for all formats is established by reading and writing only the PNM format directly while the netpbm standalone apps take care of the necessary conversions. In accordance with netpbm parlance PNM stands here for 'portable any map' meaning any of the PBM/PGM/PPM formats.</p>
<p>As it appeared to be a reasonable place this package also contains the routine wmpeg to write mpeg movies from PDLs representing image stacks (the image stack is first written as a sequence of PPM images into some temporary directory). For this to work you need the program ffmpeg also.</p> <h3>Configuration</h3>
<p>The executables from the netpbm package are assumed to be in your path. Problems in finding the executables may show up as PNM format errors when calling wpic/rpic. If you run into this kind of problem run your program with perl &quot;-w&quot; so that perl prints a message if it can't find the filter when trying to open the pipe. [']</p> <h2>FUNCTIONS</h2> <h3>rpiccan, wpiccan</h3>
<p>Test which image formats can be read/written</p>

<pre>   $im = PDL-&gt;rpic('PDL.jpg') if PDL-&gt;rpiccan('JPEG');
   @wformats = PDL-&gt;wpiccan();
</pre>
<p>finds out if PDL::IO::Pic can read/write certain image formats. When called without arguments returns a list of supported formats. When called with an argument returns true if format is supported on your computer (requires appropriate filters in your path), false otherwise.</p> <h3>rpic</h3>
<p>Read images in many formats with automatic format detection.</p>

<pre>    $im = rpic $file;
    $im = PDL-&gt;rpic 'PDL.jpg' if PDL-&gt;rpiccan('JPEG');
</pre>
<p><i>Options</i></p>

<pre>    FORMAT  =&gt;  'JPEG'   # explicitly read this format
    XTRAFLAGS =&gt; '-nolut'  # additional flags for converter
</pre>
<p>Reads image files in most of the formats supported by netpbm. You can explicitly specify a supported format by additionally passing a hash containing the FORMAT key as in</p>

<pre>    $im = rpic ($file, {FORMAT =&gt; 'GIF'});
</pre>
<p>This is especially useful if the particular format isn't identified by a magic number and doesn't have the 'typical' extension or you want to avoid the check of the magic number if your data comes in from a pipe. The function returns a pdl of the appropriate type upon completion. Option parsing uses the PDL::Options module and therefore supports minimal options matching.</p>
<p>You can also read directly into an existing pdl that has to have the right size(!). This can come in handy when you want to read a sequence of images into a datacube, e.g.</p>

<pre>  $stack = zeroes(byte,3,500,300,4);
  rpic $stack-&gt;slice(':,:,:,(0)'),&quot;PDL.jpg&quot;;
</pre>
<p>reads an rgb image (that had better be of size (500,300)) into the first plane of a 3D RGB datacube (=4D pdl datacube). You can also do transpose/inversion upon read that way.</p> <h3>wpic</h3>
<p>Write images in many formats with automatic format selection.</p>

<pre>   Usage: wpic($pdl,$filename[,{ options... }])
</pre>

<pre>    wpic $pdl, $file;
    $im-&gt;wpic('web.gif',{LUT =&gt; $lut});
    for (@images) {
      $_-&gt;wpic($name[0],{CONVERTER =&gt; 'ppmtogif'})
    }
</pre>
<p>Write out an image file. Function will try to guess correct image format from the filename extension, e.g.</p>

<pre>    $pdl-&gt;wpic(&quot;image.gif&quot;)
</pre>
<p>will write a gif file. The data written out will be scaled to byte if input is of type float/double. Input data that is of a signed integer type and contains negative numbers will be rejected (assuming the user should have the desired conversion to an unsigned type already). A number of options can be specified (as a hash reference) to get more direct control of the image format that is being written. Valid options are (key =&gt; example_value):</p>

<pre>   CONVERTER  =&gt; 'ppmtogif',   # explicitly specify pbm converter
   FLAGS      =&gt; '-interlaced -transparent 0',  # flags for converter
   IFORM      =&gt; 'PGM',        # explicitly specify intermediate format
   XTRAFLAGS  =&gt; '-imagename iris', # additional flags to defaultflags
   FORMAT     =&gt; 'PCX',        # explicitly specify output image format
   COLOR      =&gt; 'bw',         # specify color conversion
   LUT        =&gt; $lut,         # use color table information
</pre>
<p>Option parsing uses the PDL::Options module and therefore supports minimal options matching. A detailed explanation of supported options follows.</p>
<dl> 
<dt>CONVERTER</dt> 
<dd>directly specify the converter, you had better know what you are doing, e.g.  <pre>  CONVERTER  =&gt; 'ppmtogif',
    </pre> </dd> 
<dt>FLAGS</dt> 
<dd>flags to use with the converter; ignored if !defined($$hints{CONVERTER}), e.g. with the gif format  <pre>  FLAGS      =&gt; '-interlaced -transparent 0',
    </pre> </dd> 
<dt>IFORM</dt> 
<dd>intermediate PNM/PPM/PGM/PBM format to use; you can append the strings 'RAW' or 'ASCII' to enforce those modes, eg IFORMAT=&gt;'PGMRAW' or  <pre>  IFORM    =&gt; 'PGM',
    </pre> </dd> 
<dt>XTRAFLAGS</dt> 
<dd>additional flags to use with an automatically chosen converter, this example works when you write SGI files (but will give an error otherwise)  <pre>  XTRAFLAGS =&gt; '-imagename iris',
    </pre> </dd> 
<dt>FORMAT</dt> 
<dd>explicitly select the format you want to use. Required if wpic cannot figure out the desired format from the file name extension. Supported types are currently TIFF,GIF,SGI,PNM,JPEG,PS,RAST(Sun Raster),IFF,PCX, e.g.  <pre>   FORMAT     =&gt; 'PCX',
    </pre> </dd> 
<dt>COLOR</dt> 
<dd>you want black and white (value <b>bw</b>), other possible value is <b>bwdither</b> which will write a dithered black&amp;white image from the input data, data conversion will be done appropriately, e.g.  <pre>   COLOR      =&gt; 'bw',
    </pre> </dd> 
<dt>LUT</dt> 
<dd>This is a palette image and the value of this key should be a pdl containing an RGB lookup table (3,x), e.g.  <pre>   LUT        =&gt; $lut,
    </pre> </dd>
</dl>
<p>Using the CONVERTER hint you can also build a pipe and perform several netpbm operations to get the special result you like. Using it this way the first converter/filecommand in the pipe should be specified with the CONVERTER hint and subsequent converters + flags in the FLAGS hint. This is because wpic tries to figure out the required format to be written by wpnm based on the first converter. Be careful when using the PBMBIN var as it will only be prepended to the converter. If more converters are in the FLAGS part specify the full path unless they are in your PATH anyway.</p>
<p>Example:</p>

<pre>   $im-&gt;wpic('test.ps',{CONVERTER  =&gt; 'pgmtopbm',
                    FLAGS =&gt; &quot;-dither8 | pnmtops&quot; })
</pre>
<p>Some of the options may appear silly at the moment and probably are. The situation will hopefully improve as people use the code and the need for different/modified options becomes clear. The general idea is to make the function perl compliant: easy things should be easy, complicated tasks possible.</p> <h3>rim</h3>
<pre> Usage: $x = rim($file);
 or       rim($x,$file);
</pre>
<p>Read images in most formats, with improved RGB handling.</p>
<p>You specify a filename and get back a PDL with the image data in it. Any PNM handled format or FITS will work. In the second form, $x is an existing PDL that gets loaded with the image data.</p>
<p>If the image is in one of the standard RGB formats, then you get back data in (&lt;X&gt;,&lt;Y&gt;,&lt;RGB-index&gt;) format -- that is to say, the third dim contains the color information. That allows you to do simple indexing into the image without knowing whether it is color or not -- if present, the RGB information is silently broadcasted over. (Contrast &quot;rpic&quot;, which munges the information by putting the RGB index in the 0th dim, screwing up subsequent broadcasting operations).</p>
<p>If the image is in FITS format, then you get the data back in exactly the same order as in the file itself.</p>
<p>Images with a &quot;.Z&quot; or &quot;.gz&quot; extension are assumed to be compressed with UNIX &quot;compress&quot; or &quot;gzip&quot;, respectively, and are automatically uncompressed before reading.</p>
<p>OPTIONS</p>
<p>The same as &quot;rpic&quot;, which is used as an engine:</p>
<dl> 
<dt>FORMAT</dt> 
<dd>If you don't specify this then formats are autodetected. If you do specify it then only the specified interpreter is tried. For example,  <pre>  $x = rim(&quot;foo.gif&quot;,{FORMAT=&gt;&quot;JPEG&quot;})
    </pre> <p>forces JPEG interpretation.</p> </dd> 
<dt>XTRAFLAGS</dt> 
<dd>Contains extra command line flags for the pnm interpreter. For example,  <pre>  $x = rim(&quot;foo.jpg&quot;,{XTRAFLAGS=&gt;&quot;-nolut&quot;})
    </pre> <p>prevents use of a lookup table in JPEG images.</p> </dd>
</dl> <h3>wim</h3>
<p>Write a pdl to an image file with selected type (or using filename extensions)</p>

<pre>  wim $pdl,$file;
  $pdl-&gt;wim(&quot;foo.gif&quot;,{LUT=&gt;$lut});
</pre>
<p>Write out an image file. You can specify the format explicitly as an option, or the function will try to guess the correct image format from the filename extension, e.g.</p>

<pre>  $pdl-&gt;wim(&quot;image.gif&quot;);
  $pdl-&gt;wim(&quot;image.fits&quot;);
</pre>
<p>will write a gif and a FITS file. The data written out will be scaled to byte if the input if of type float/double. Input data that is of a signed integer type and contains negative numbers will be rejected.</p>
<p>If you append &quot;.gz&quot; or &quot;.Z&quot; to the end of the file name, the final file will be automatically compressed with &quot;gzip&quot; | &quot;compress&quot;, respectively.</p>
<p>OPTIONS</p>
<p>You can pass in a hash ref whose keys are options. The code uses the PDL::Options module so unique abbreviations are accepted. Accepted keys are the same as for &quot;wpic&quot;, which is used as an engine:</p>
<dl> 
<dt>CONVERTER</dt> 
<dd>Names the converter program to be used by pbmplus (e.g. &quot;ppmtogif&quot; to output a gif file)</dd> 
<dt>FLAGS</dt> 
<dd>Flags that should be passed to the converter (replacing any default flag list) e.g. &quot;-interlaced&quot; to make an interlaced GIF</dd> 
<dt>IFORM</dt> 
<dd>Explicitly specifies the intermediate format (e.g. PGM, PPM, or PNM).</dd> 
<dt>XTRAFLAGS</dt> 
<dd>Flags that should be passed to the converter (in addition to any default flag list).</dd> 
<dt>FORMAT</dt> 
<dd>Explicitly specifies the output image format (allowing pbmplus to pick an output converter)</dd> 
<dt>COLOR</dt> 
<dd>Specifies color conversion (e.g. 'bw' converts to black-and-white; see pbmplus for details).</dd> 
<dt>LUT</dt> 
<dd>Use color-table information</dd>
</dl> <h3>rmpeg</h3>
<p>Read an image sequence (a (3,x,y,n) byte pdl) from an animation.</p>

<pre>  $ndarray = rmpeg('movie.mpg'); # $ndarray is (3,x,y,nframes) byte
</pre>
<p>Reads a stack of RGB images from a movie. While the format generated is nominally MPEG, the file extension is used to determine the video encoder type. It uses the program &quot;ffmpeg&quot;, and throws an exception if not found.</p> <h3>wmpeg</h3>
<p>Write an image sequence (a (3,x,y,n) byte pdl) as an animation.</p>

<pre>  $ndarray-&gt;wmpeg('movie.mpg'); # $ndarray is (3,x,y,nframes) byte
</pre>
<p>Writes a stack of RGB images as a movie. While the format generated is nominally MPEG, the file extension is used to determine the video encoder type. E.g. <i>.mpg</i> for MPEG-1 encoding, <i>.mp4</i> for MPEG-4 encoding, <i>.gif</i> for GIF animation</p>
<p>&quot;wmpeg&quot; requires a 4-D pdl of type <b>byte</b> as input. The first dim <b>has</b> to be of size 3 since it will be interpreted as RGB pixel data. &quot;wmpeg&quot; returns 1 on success and undef on failure.</p>

<pre>  use strict; use warnings;
  use PDL;
  use PDL::IO::Pic;
  my ($width, $height, $framecount, $xvel, $maxheight, $ballsize) = (320, 80, 100, 15, 60, 8);
  my $frames = zeros byte, $width, $height, $framecount;
  my $coords = yvals(3, $framecount); # coords for drawing ball, all val=frameno
  my ($xcoords, $ycoords) = map $coords-&gt;slice($_), 0, 1;
  $xcoords *= $xvel; # moves $xvel pixels/frame
  $xcoords .= $width - abs(($xcoords % (2*$width)) - $width); # back and forth
  my $sqrtmaxht = sqrt $maxheight;
  $ycoords .= indx($maxheight - ((($ycoords % (2*$sqrtmaxht)) - $sqrtmaxht)**2));
  my $val = pdl(byte,250);  # start with white
  $frames-&gt;range($coords, [$ballsize,$ballsize,1], 't') .= $val;
  $frames = $frames-&gt;dummy(0, 3)-&gt;copy; # now make the movie
  $frames-&gt;wmpeg('bounce.gif');  # or bounce.mp4, ffmpeg deals OK
  # iterate running this with:
  rm bounce.gif; perl scriptname.pl &amp;&amp; animate bounce.gif
</pre>
<p>Some of the input data restrictions will have to be relaxed in the future but routine serves as a proof of principle at the moment. It uses the program ffmpeg to encode the frames into video. Currently, wmpeg doesn't allow modification of the parameters written through its calling interface. This will change in the future as needed.</p>
<p>In the future it might be much nicer to implement a movie perl object that supplies methods for manipulating the image stack (insert, cut, append commands) and a final movie-&gt;<b>make()</b> call would invoke ffmpeg on the picture stack (which will only be held on disk). This should get around the problem of having to hold a huge amount of data in memory to be passed into wmpeg (when you are, e.g. writing a large animation from PDL3D rendered fly-throughs).</p> <h3>imageformat</h3>
<p>Figure out the format of an image file from its magic numbers, or else, from its extension.</p>
<p>Currently recognized image formats are: PNM, GIF, TIFF, JPEG, SGI, RAST, IFF, PCX, PS, FITS, PNG, XBM. If the format can not be determined, the string 'UNKNOWN' is returned.</p>

<pre>    $format=imageformat($path); # find out image format of certain file
    print &quot;Unknown image format&quot; if $format eq 'UNKNOWN';
    $canread=rpiccan($format); # check if this format is readable in this system
    if($canread){
        $pdl=rpic($path) ; # attempt to read image ONLY if we can
    } else {
        print &quot;Image can't be read\n&quot;; # skip unreadable file
    }
</pre> <h2>BUGS</h2>
<p>Currently only a random selection of converters/formats provided by pbmplus/netpbm is supported. It is hoped that the more important formats are covered. Other formats can be added as needed. Please send patches to the author.</p> <h2>AUTHOR</h2>
<p>Copyright (C) 1996,1997 Christian Soeller &lt;c.soeller@auckland.ac.nz&gt; All rights reserved. There is no warranty. You are allowed to redistribute this software / documentation under certain conditions. For details, see the file COPYING in the PDL distribution. If this file is separated from the PDL distribution, the copyright notice should be included in the file.</p>
