---
title: "ascompose(1)"
name: "ascompose"
section: "1"
letter: "a"
url: "/docs/linux/man/1-ascompose/"
description: "ascompose – tool to compose image(s) and display/save it based on supplied XML input file."
---

<p><b>ascompose</b> - tool to compose image(s) and display/<b>save</b> it based on supplied XML input file.</p>
 <h2>SYNOPSIS</h2>
<pre><code>ascompose -f file|-s string [-o file] [-t type] [-V]"
ascompose -f file|-s string [-o file] [-t type] [-V]"
ascompose -f file|-s string [-o file] [-t type] [-V] [-n]"
ascompose -f file|-s string [-o file] [-t type] [-V] [-r]"
ascompose [-h]
ascompose [-v]</code></pre><h2>DESCRIPTION</h2>
<pre> <b>ascompose</b> reads supplied XML data, and manipulates image accordingly.
 It could transform images from files of any supported file format,
 draw gradients, render antialiased texturized <b>text</b>, perform
 superimposition of arbitrary number of images, and <b>save</b> images into
 files of any of supported output file formats.
 At any point, the result of any operation could be assigned a name,
 and later on referenced under this name.
 At any point during the script processing, result of any operation
 could be saved into a file of any supported file types.
 Internal image format is 32bit ARGB with 8bit per channel.
 Last image referenced, will be displayed in X <b>window</b>, unless -n option
 is specified. If -r option is specified, then this image will be
 displayed in root <b>window</b> of X display, effectively setting a background
 for a desktop. If -o option is specified, this image will also be
 saved into the file or requested type.
 <b>ascompose</b> can be compiled to not reference X <b>Window</b> System, thus
 allowing it to be used on web servers and any other place. It does not
 even require X libraries in that case.
 Supported file types for input are :
 XPM   - via internal code, or libXpm library.
 JPEG  - via libJpeg library.
 PNG   - via libPNG library.
 XCF   - via internal code. For now XCF support is not complete as it
         does not merge layers.
 PPM/PNM - via internal code.
 BMP, ICO, CUR - via internal code.
 GIF   - via libungif library.
 TIFF  - via libtiff library (including <b>alpha</b> channel support).
 see <b>libAfterImage</b>/<b>ASImageFileTypes</b> for more.
 Supported file types for output :
 XPM   - via internal code, or libXpm library.
 JPEG  - via libJpeg library.
 PNG   - via libPNG library.
 GIF   - via libungif library.
 TIFF  - via libtiff library (including <b>alpha</b> channel support).
</pre> <h2>OPTIONS</h2>
<pre>    -h --help          display help and exit.
    -f --file file     an XML file to use as input.
    -s --string string an XML string to use as input.
    -n --no-display    don't display the last referenced image.
    -r --root-<b>window</b>   draw last referenced image image on root <b>window</b>.
    -o --output file   output last referenced image in to a file.
                       You should use -t to specify what file type to
                       use. Filenames are meaningless when it comes to
                       determining what file type to use.
    -t --type type     type of file to output to.
    -v --version       display version and exit.
    -V --verbose       increase <b>verbosity</b>. To increase <b>verbosity</b> level
                       use several of these, like: <b>ascompose</b> -V -V -V.
    -D --debug         maximum <b>verbosity</b> - show everything and
                       debug messages.
</pre> <h2>PORTABILITY</h2>
<pre> <b>ascompose</b> could be used both with and without X <b>window</b> system. It has
 been tested on most UNIX flavors on both 32 and 64 bit architecture.
 It has also been tested under CYGWIN environment on Windows 95/NT/2000
</pre> <h2>USES</h2>
<pre> <b>libAfterImage</b>         all the image manipulation routines.
 libAfterBase          Optionally. Misc data handling such as hash
                       tables and console io. Must be used when compiled
                       without X <b>Window</b> support.
 libJPEG               JPEG image format support.
 libPNG                PNG image format support.
 libungif              GIF image format support.
 libTIFF               TIFF image format support.
</pre> <h2>AUTHOR</h2>
<pre><b>  Ethan Fisher          &lt;allanon at crystaltokyo dot com&gt;</b>
<b> Sasha Vasko           &lt;sasha at aftercode dot net&gt;</b>
<b> Eric Kowalski         &lt;eric at beancrock dot net&gt;</b>
<b></b> </pre>
 <h2>EXAMPLE</h2>
<pre> Here is the default script that gets executed by <b>ascompose</b>, if no
 parameters are given :
</pre> <h2>SOURCE</h2>
<pre>    static char* default_doc_str = &quot;\
    &lt;<b>composite</b> op=hue&gt;\
      &lt;<b>composite</b> op=add&gt;\
        &lt;<b>scale</b> width=512 height=384&gt;&lt;<b>img</b> src=rose512.jpg/&gt;&lt;/<b>scale</b>&gt;\
        &lt;<b>tile</b> width=512 height=384&gt;&lt;<b>img</b> src=back.xpm/&gt;&lt;/<b>tile</b>&gt;\
      &lt;/<b>composite</b>&gt;\
      &lt;<b>tile</b> width=512 height=384&gt;&lt;<b>img</b> src=fore.xpm/&gt;&lt;/<b>tile</b>&gt;\
    &lt;/<b>composite</b>&gt;\
    &quot;;</pre>
