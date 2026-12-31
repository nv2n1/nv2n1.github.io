---

title: "djvumake(1)"
name: "djvumake"
section: "1"
letter: "d"
url: "/docs/linux/man/1-djvumake/"
description: "djvumake – Assemble DjVu image files."
---

<p>djvumake – Assemble DjVu image files.</p>
 <h2>SYNOPSIS</h2>
<pre><code>djvumake djvufile [chkid=argument]...</code></pre><h2>DESCRIPTION</h2>
<p>Program <b>djvumake</b> assembles a single-page DjVu file <i>djvufile</i> by copying or creating chunks according to the provided arguments. Supported arguments are as follows:</p>
<dl> 
<dt><b>INFO=</b><i>w</i><b>,</b><i>h</i><b>,</b><i>dpi</i></dt> 
<dd>Create the initial information chunk. Arguments <i>w</i>, <i>h</i>, and <i>dpi</i> describe the width, height and resolution of the image. All arguments may be omitted. The default resolution is 300 dpi. The default width and height will be retrieved from the first mask chunk specified in the command line options.</dd> 
<dt><b>Sjbz=</b><i>jb2file</i></dt> 
<dd>Create a <small>JB2</small> foreground mask chunk. File <i>jb2file</i> may contain raw JB2 data, or be a DjVu file containing JB2 data such as those produced by program <b>cjb2</b>.</dd> 
<dt><b>Smmr=</b><i>mmrfile</i></dt> 
<dd>Create a <small>MMR/G4</small> foreground mask chunk. File <i>mmrfile</i> may contain raw MMR data or be a DjVu file containing MMR data.</dd> 
<dt><b>BG44=</b><i>iw44file</i><b>[:</b><i>n</i><b>]</b></dt> 
<dd>Create one or more <small>IW44</small> background chunks. File <i>iw44file</i> must contain <small>IW44</small> data. Such files can be obtained by compressing the background image with program <b>c44</b> and extracting the raw <small>IW44</small> data using program <b>djvuextract</b>. The optional argument <i>n</i> indicates the number of chunks to copy from the IW44 file. Omitting the number of chunks copies all available chunks.</dd> 
<dt><b>BGjp=</b><i>jpegfile</i></dt> 
<dd>Create a <small>JPEG</small> encoded background chunk. File <i>jpegfile</i> must contain <small>JPEG</small> encoded data.</dd> 
<dt><b>BG2k=</b><i>jpegfile</i></dt> 
<dd>Create a <small>JPEG-2000</small> background chunk. File <i>jpegfile</i> must contain <small>JPEG-2000</small> encoded data. The DjVu decoder does not yet display files containing JPEG-2000 data.</dd> 
<dt><b>FGbz=(</b><i>filename</i><b>|{#</b><i>color</i><b>[:</b><i>x</i><b>,</b><i>y</i><b>,</b><i>w</i><b>,</b><i>h</i><b>]})</b></dt> 
<dd>Create a foreground color chunk describing one solid color for each <small>JB2</small> encoded mark. The argument can be the name <i>filename</i> of a file containing the raw data. Such files are best created using program <b><a href="/docs/linux/man/1-djvuextract/">djvuextract</a></b>(1). Alternatively the argument could describe a sequence of color zones. Each color zone specifies a color name <i>color</i>, and optionally the coordinates <i>x</i>,<i>y</i>,<i>w</i>,<i>h</i> of a rectangle. Each mark receives the color of the last color zone whose rectangle intersects the bounding box of the mark. The mark is painted black if its bounding box does not intersect one of the zones. The rectangle coordinates are expressed in pixels with the origin at the bottom left corner of the page. The full page is assumed when no rectangle coordinates are specified. Color names can be specified with exactly six hexadecimal digits, e.g. <b>FGbz=#FF8080</b>, or by one of the following sixteen HTML color names defined by the W3C, e.g. <b>FGbz=#red</b>. <br/> <table style="border-style: solid;"> <tr> <td><b>aqua</b></td> <td><b>black</b></td> <td><b>blue</b></td> <td><b>fuchsia</b></td> </tr> <tr> <td><b>gray</b></td> <td><b>green</b></td> <td><b>lime</b></td> <td><b>maroon</b></td> </tr> <tr> <td><b>navy</b></td> <td><b>olive</b></td> <td><b>purple</b></td> <td><b>red</b></td> </tr> <tr> <td><b>silver</b></td> <td><b>teal</b></td> <td><b>white</b></td> <td><b>yellow</b></td> </tr> </table> </dd> 
<dt><b>FG44=</b><i>iw44file</i></dt> 
<dd>Create a <small>IW44</small> foreground color chunk. File <i>iw44file</i> must contain <small>IW44</small> data. Such files can be obtained by compressing the background image with command <b>c44</b> and extracting the raw <small>IW44</small> data using program <b>djvuextract</b>. Only the first chunk is copied.</dd> 
<dt><b>FGjp=</b><i>jpegfile</i></dt> 
<dd>Create a <small>JPEG</small> foreground color chunk.</dd> 
<dt><b>FG2k=</b><i>jpegfile</i></dt> 
<dd>Create a <small>JPEG-2000</small> foreground color chunk. The DjVu decoder does not yet display files containing JPEG-2000 data.</dd> 
<dt><b>INCL=</b><i>fileid</i></dt> 
<dd>Create a DjVu3 include chunk pointing to the component file named <i>fileid</i>. The resulting file should then be included into a multipage document using command <b>djvm</b>.</dd> 
<dt><b>Djbz=</b><i>jb2file</i></dt> 
<dd>Create a <small>JB2</small> shape dictionary. File <i>jb2file</i> must contain raw JB2 data describing a JB2 dictionary.</dd> 
<dt><b>PPM=</b><i>ppmfile</i></dt> 
<dd>Create a <small>IW44</small> background chunk and a <small>IW44</small> foreground color chunk by masking and subsampling the <small>PPM</small> file <i>ppmfile.</i> <p>Assume, for instance, that we have a <small>PPM</small> image <b>myimage.ppm</b> and an identically sized <small>PBM</small> bitonal image <b>mymask.pbm</b> whose black pixels indicate which pixels belong to the foreground. Such a bitonal file might have been obtained by thresholding or color-keying the <small>PPM</small> image. We can then produce a DjVuDocument image using the following two commands:</p> </dd>
<dd><b>cjb2 mymask.pbm mymask.djvu</b> <br/> <b>djvumake my.djvu Sjbz=mymask.djvu PPM=myimage.ppm</b></dd></dl>
<p>The DjVu specification documents in the directory <b>doc</b> of the DjVuLibre distribution provide the authoritative information about the composition of a legal DjVu image file.</p>
 <h2>CREDITS</h2>
<p>This program was written by Léon Bottou &lt;leonb@users.sourceforge.net&gt; and was then improved by Andrei Erofeev &lt;andrew_erofeev@yahoo.com&gt;, Bill Riemers &lt;docbill@sourceforge.net&gt; and many others.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-djvu/">djvu</a></b>(1), <b><a href="/docs/linux/man/1-djvuextract/">djvuextract</a></b>(1), <b><a href="/docs/linux/man/1-cjb2/">cjb2</a></b>(1), <b><a href="/docs/linux/man/1-c44/">c44</a></b>(1)</p>
