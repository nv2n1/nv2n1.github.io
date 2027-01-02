---
title: "tifffastcrop(1)"
name: "tifffastcrop"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tifffastcrop/"
description: "tifffastcrop takes a single-image TIFF file, reads the rectangular region of width w, length l, and top left corner at position (x,y) in pixels and stores it into a new file."
---

<pre>  tifffastcrop - extracts (crops) a rectangular region from a tiff 
file, avoiding loading the full source image input.tif into memory.</pre>
 <h2>USAGE</h2>
<pre>  tifffastcrop [options] -E x,y,w,l input.tif [output]</pre>
 <h2>DESCRIPTION</h2>
<p>tifffastcrop takes a single-image TIFF file, reads the rectangular region of width w, length l, and top left corner at position (x,y) in pixels and stores it into a new file. The function is similar to what tiffcrop from LibTIFF does but tifffastcrop works also on very large TIFF files and it tries to read as little as possible from the source image into memory, whereas many programs open the whole image even if a very small region is requested. Therefore, it is much faster on large files.</p>

<p>If the &quot;output&quot; name is provided, the result is stored into a file with that name, in the format guessed from the extension of this filename if guess is possible (and in TIFF format if not), or in the format specified by options. Otherwise, the name given to the output file is created by adding the specification of the cropped region after the name of the original image and before the extension.</p>

 <h2>PERFORMANCES</h2>
<p>In principle, cropping a (small) region from a large TIFF file can also be achieved with several tools, as tiffcrop, ImageMagick and GraphicsMagick. However, most of the programs start with opening and deciphering the whole image either in memory or in a huge temporary file on the disk, which makes them quite slow, and often unable to complete the task by lack of memory.</p>

<p>In contrast, tifffastcrop reads as little as possible from the source image. If the input file is a tiled TIFF with reasonable tile size, it should read barely more than the cropped region. This yields speedup and guarantees successful termination of the process even on computers with modest memory. Eg. to crop a region of size 256x256 pixels in the middle of a JPEG-compressed tiled TIFF image of size 180224x70144, on a computer with 16 GiB of RAM and an i7 CPU, tifffastcrop needs 0.3 seconds while GraphicsMagick needs more than 80 minutes and tiffcrop and ImageMagick fail.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-v</b></dt> 
<dd>Verbose monitoring.  </dd> 
<dt><b>-T</b></dt> 
<dd>Do not report TIFF errors or warnings. Under Windows, they are reported with noisy dialog boxes.  </dd> 
<dt><b>-E &lt;x in pixels&gt;,&lt;y in pixels&gt;,&lt;width in pixels&gt;,&lt;length in pixels&gt;</b></dt> 
<dd> <p>Specification of the rectangular region to extract (crop). The top left corner (x,y) has to be inside the source image. Special value -1 for width or length means &quot;as big as possible&quot;. If the rectangle extends beyond the limits of the source image, its dimensions are adjusted. Examples: -E 10,20,512,256 or -E 0,0,-1,-1 (the latter means full image, whatever its dimensions).</p>  </dd> 
<dt><b>-o &lt;offset in bytes&gt;</b></dt> 
<dd> <p>Specify that only image in TIFF directory at position offset in source file will be read and handled. Takes precedence over -d option.</p>  </dd> 
<dt><b>-d &lt;range 1&gt;[,&lt;range 2&gt;...]</b></dt> 
<dd> <p>Specify non-empty ranges of TIFF directory numbers (starting at 0) from which extracts should be made. A range is specified as &lt;starting number&gt;-&lt;ending number&gt; or &lt;starting number&gt;:&lt;ending number&gt;. Ending number is included: for instance, range 3-3 means fourth directory. If starting number is omitted, is it assumed to be 0 (first directory). If ending number is omitted or -1, it means the last directory of the file.</p> <p> <br/> If several -d options are given, their ranges cumulate.</p>  </dd> 
<dt><b>-j[#]</b></dt> 
<dd>Requests output of JPEG files rather than the default TIFF. Optional number # in the range 0 to 100 indicates wanted JPEG quality (default is 75).  </dd> 
<dt><b>-p[#]</b></dt> 
<dd>Requests output of PNG files rather than the default TIFF. Optional number # in the range 0 to 9 indicates wanted PNG compression level (default is currently 6). <p> <br/> If several of -j, -p, and -c options are given, only the last one takes effect.</p>  </dd> 
<dt><b>-c &lt;method&gt;[:opt[:opt]...]</b></dt> 
<dd>Requests output of TIFF files compressed with method. Method can be `none' for no compression, `jpeg', `lzw', `zip'... as provided by the LibTIFF library (see libtiff (3TIFF)). By default, the same compression as in the input TIFF file is used. <p> <br/> Method-specific details of the wished compression can be specified by adding one or several group of characters starting with a colon `:' after the methods's name, as follows.</p> <p>Option to (TIFF compressed with) JPEG method: <br/> :# set compression quality level as in option -j (see above).</p> <p>LZW, Deflate (zip) and LZMA2 options: <br/> :# set predictor value <br/> :p# set compression level.</p> <p>For example, -c lzw:2 to get LZW-encoded data with horizontal differencing, -c zip:3:p9 for Deflate encoding with maximum compression level and floating point predictor, -c jpeg:r:50 for JPEG-encoded RGB data at quality 50%.</p> <p> <br/> If several of -j, -p, and -c options are given, only the last one takes effect.</p>  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>tiffsplittiles(1), tiffmakemosaic(1), <a href="/docs/linux/man/1-tiffsplit/">tiffsplit</a>(1), <a href="/docs/linux/man/1-tiffcrop/">tiffcrop</a>(1),</b> libtiff(3TIFF)</p>

<p><b>Home Page</b></p>
<pre>https://pperso.ijclab.in2p3.fr/page_perso/Deroulers/software/largetifftools/</pre>
 <h2>AUTHOR</h2>
<p>Christophe Deroulers</p>
