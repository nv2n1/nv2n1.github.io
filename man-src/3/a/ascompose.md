---
title: "ascompose(3)"
name: "ascompose"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ascompose/"
description: "ascompose – provides access to libAfterImage functionality, using scripts written in custom XML dialect libAfterImage/ascompose"
---

<p><b>ascompose</b> - provides access to libAfterImage functionality, using scripts written in custom XML dialect libAfterImage/ascompose</p> <h2>NAMEascompose</h2>
<p>is a tool to compose image(s) and display/save it based on supplied XML input file.</p>
 <h2>SYNOPSIS</h2>
<pre><code>ascompose -f file|-s string [-o file] [-t type] [-V] ascompose -i include_file [-i more_include_file ... ]
-f file|-s string [-o file] [-t type] [-V] ascompose -f file|-s string [-o file] [-t type] [-V] [-n] ascompose -f file|-s string [-o file] [-t type [-c compression_level]]
[-V] [-r] ascompose [-h] ascompose [-v]</code></pre><h2>DESCRIPTION</h2><p>ascompose reads supplied XML data, and manipulates image accordingly. It could transform images from files of any supported file format, draw gradients, render antialiased texturized text, perform superimposition of arbitrary number of images, and save images into files of any of supported output file formats.</p>
<p>At any point, the result of any operation could be assigned a name, and later on referenced under this name.</p>
<p>At any point during the script processing, result of any operation could be saved into a file of any supported file types.</p>
<p>Internal image format is 32bit ARGB with 8bit per channel.</p>
<p>Last image referenced, will be displayed in X window, unless -n option is specified. If -r option is specified, then this image will be displayed in root window of X display, effectively setting a background for a desktop. If -o option is specified, this image will also be saved into the file or requested type.</p>
<p>ascompose can be compiled to not reference X Window System, thus allowing it to be used on web servers and any other place. It does not even require X libraries in that case.</p>
<p>Supported file types for input are : XPM - via internal code, or libXpm library. JPEG - via libJpeg library. PNG - via libPNG library. XCF - via internal code. For now XCF support is not complete as it <br/> does not merge layers. PPM/PNM - via internal code. BMP, ICO, CUR - via internal code. GIF - via libungif library. TIFF - via libtiff library (including alpha channel support). see libAfterImage/ASImageFileTypes for more.</p>
<p>Supported file types for output : XPM - via internal code, or libXpm library. JPEG - via libJpeg library. PNG - via libPNG library. GIF - via libungif library. TIFF - via libtiff library (including alpha channel support). <br/>
</p>
 <h2>OPTIONS</h2><p> -h --help display help and exit. <br/> -f --file file an XML file to use as input. <br/> -s --string string an XML string to use as input. <br/> -n --no-display don't display the last referenced image. <br/> -r --root-window draw last referenced image image on root window. <br/> -o --output file output last referenced image in to a file. <br/> You should use -t to specify what file type to <br/> use. Filenames are meaningless when it comes to <br/> determining what file type to use. <br/> -t --type type type of file to output to. <br/> -c --compress level compression level. <br/> -v --version display version and exit. <br/> -V --verbose increase verbosity. To increase verbosity level <br/> use several of these, like: ascompose -V -V -V. <br/> -D --debug maximum verbosity - show everything and <br/> debug messages. <br/> -i --include file include file as input prior to processing main <br/> file. <br/>
</p>
 <h2>PORTABILITY</h2><p>ascompose could be used both with and without X window system. It has been tested on most UNIX flavors on both 32 and 64 bit architecture. It has also been tested under CYGWIN environment on Windows 95/NT/2000 <br/>
</p>
 <h2>USES</h2><p>libAfterImage all the image manipulation routines. libAfterBase Optionally. Misc data handling such as hash <br/> tables and console io. Must be used when compiled <br/> without X Window support. libJPEG JPEG image format support. libPNG PNG image format support. libungif GIF image format support. libTIFF TIFF image format support. <br/>
</p>
 <h2>AUTHOR</h2><p>Ethan Fisher &lt;allanon at crystaltokyo dot com&gt; Sasha Vasko &lt;sasha at aftercode dot net&gt; Eric Kowalski &lt;eric at beancrock dot net&gt; <br/> libAfterImage/ascompose/sample</p> <h2>EXAMPLE</h2><p>Here is the default script that gets executed by ascompose, if no parameters are given : <br/>
</p>
 <h2>SOURCE</h2><p> <br/> #if 1 static char* default_doc_str = &quot;\ &lt;composite op=hue&gt;\ <br/> &lt;composite op=add&gt;\ <br/> &lt;scale width=512 height=proportional&gt;\ <br/> &lt;img id=rose src=rose512.jpg/&gt;&lt;/scale&gt;\ <br/> &lt;tile width=512 height=384&gt;&lt;img src=back.xpm/&gt;&lt;/tile&gt;\ <br/> &lt;/composite&gt;\ <br/> &lt;tile width=512 height=384&gt;&lt;img src=fore.xpm/&gt;&lt;/tile&gt;\ &lt;/composite&gt;\ &lt;printf format=\&quot;original image width=%d\n\&quot; var=\&quot;rose.width\&quot;/&gt;\ &lt;printf format=\&quot;original image height=%d\n\&quot; var=\&quot;rose.height\&quot;/&gt;\ &lt;printf format=\ \&quot;original image size in pixels=%d\n\&quot; val=$rose.width*$rose.height/&gt;&quot;; #else static char* default_doc_str = &quot;\ <br/> &lt;composite op=add&gt;\ <br/> &lt;scale width=512 height=proportional&gt;\ <br/> &lt;img id=rose src=rose512.jpg/&gt;&lt;/scale&gt;\ <br/> &lt;tile width=512 height=384&gt;&lt;img src=back.xpm/&gt;&lt;/tile&gt;\ <br/> &lt;/composite&gt;&quot;; #endif <br/>
</p>
