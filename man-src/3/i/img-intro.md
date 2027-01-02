---
title: "img-intro(3)"
name: "img-intro"
section: "3"
letter: "i"
url: "/docs/linux/man/3-img-intro/"
description: "img – Introduction to Img"
---

<p>img – Introduction to Img</p> <h2>SYNOPSIS</h2>
<p>package require Img ?2.1?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p><b>Img</b> is a collection of format handlers for the <b>Tk</b> <i>photo</i> [https://www.tcl.tk/man/tcl9.0/TkCmd/photo.html] image type.</p>
<p>Sources and binaries of <b>Img</b> are available at <i>SourceForge</i> [https://sourceforge.net/projects/tkimg/].</p>
<p>The individual formats are described in more detail on their own pages.</p>
<dl> 
<dt><i>bmp</i></dt> 
<dd>Windows bitmap format. See <b>img-bmp</b>.</dd> 
<dt><i>dted*</i></dt> 
<dd>Digital Terrain Elevation Data format. See <b>img-dted</b>.</dd> 
<dt><i>flir*</i></dt> 
<dd>FLIR FPF Public Image format. See <b>img-flir</b>.</dd> 
<dt><i>gif*</i></dt> 
<dd>Graphics Interchange Format. See <b>img-gif</b>.</dd> 
<dt><i>ico</i></dt> 
<dd>Windows icon format. See <b>img-ico</b>.</dd> 
<dt><i>jpeg</i></dt> 
<dd>Joint Picture Experts Group format. Based on libjpeg 9f. See <b>img-jpeg</b>.</dd> 
<dt><i>pcx</i></dt> 
<dd>Paintbrush format. See <b>img-pcx</b>.</dd> 
<dt><i>pixmap</i></dt> 
<dd>Pixmap image type. While the other formats are handlers for the <b>Tk</b> photo image type, this is a new image type for <b>Tk</b>. See <b>img-pixmap</b>.</dd> 
<dt><i>png</i></dt> 
<dd>Portable Network Graphics format. Based on libpng 1.6.47. See <b>img-png</b>.</dd> 
<dt><i>ppm</i></dt> 
<dd>Portable pixmap format. See <b>img-ppm</b>.</dd> 
<dt><i>ps*</i></dt> 
<dd>Postscript and PDF format. Requires an external application, <b>ghostview</b> for its operation. See <b>img-ps</b>.</dd> 
<dt><i>raw*</i></dt> 
<dd>Raw data format. See <b>img-raw</b>.</dd> 
<dt><i>sgi</i></dt> 
<dd>Silicon Graphics format. See <b>img-sgi</b>.</dd> 
<dt><i>sun</i></dt> 
<dd>Sun raster format. See <b>img-sun</b>.</dd> 
<dt><i>tga</i></dt> 
<dd>Truevision Targa format. See <b>img-tga</b>.</dd> 
<dt><i>tiff</i></dt> 
<dd>Tagged Image File Format. Based on libtiff 4.7.0. See <b>img-tiff</b>.</dd> 
<dt><i>window</i></dt> 
<dd>Tk window as photo image. See <b>img-window</b>.</dd> 
<dt><i>xbm</i></dt> 
<dd>X Windows Bitmap format. See <b>img-xbm</b>.</dd> 
<dt><i>xpm</i></dt> 
<dd>X Windows Pixmap format. See <b>img-xpm</b>.</dd>
</dl> <h2>NOTES</h2>
<dl> 
<dt>[1]</dt> 
<dd><b>Img</b> version 2 only works with Tcl/Tk 8.6 or newer. If using an older Tcl/Tk version, use the lastest <b>Img</b> 1.4 version.</dd> 
<dt>[2]</dt> 
<dd>Formats marked with <i>*</i> are <i>not</i> loaded when doing a <b>package require Img</b>, but must be loaded explicitly via <b>package require img::FORMAT</b>.</dd>
</dl> <h2>MULTI-PAGE IMAGES</h2>
<p>Some image formats support storage of multiple pages in a file.</p>
<p>Supported by formats <b>img-gif</b>, <b>img-ico</b>, <b>img-ps</b>, <b>img-tiff</b>.</p>
<p>A specific page can be extracted using the <b>-index</b> option. Index <b>0</b> specifies the first page.</p>
<p>There is currently no support for writing multi-page images.</p>
<p>The number of pages of an image file can either be retrieved using metadata key <i>numpages</i> (see chapter <b>Image Metadata</b>) or by checking different <b>-index</b> values.</p>
<p>For example, GIF images can have multiple pages in one file. The metadata dictionary key <i>numpages</i> is not supported for GIF images, as this property cannot be extracted fast.</p>
<p>If you need to know the number of pages, use code like in the following example:</p> <pre> proc CheckIndex { fileName fmt ind } {
     set retVal [catch {image create photo -file $fileName -format &quot;$fmt -index $ind&quot;} phImg]
     if { $retVal == 0 } {
         image delete $phImg
         return true
     }
     return false
 }
 proc GetNumPages { fileName fmt } {
     if { [CheckIndex $fileName $fmt 1] } {
         set ind 5
         while { [CheckIndex $fileName $fmt $ind] } {
             incr ind 5
         }
         incr ind -1
         while { ! [CheckIndex $fileName $fmt $ind] } {
             incr ind -1
         }
         return [expr { $ind + 1 }]
     }
     return 1
 }
 # Determine the number of pages of an animated GIF.
 set numPages [GetNumPages $imgFile &quot;gif&quot;]
</pre> <h2>IMAGE METADATA</h2>
<p>Some image formats support an individual set of metadata dictionary keys. See the <b>Tk</b> <i>photo</i> [https://www.tcl.tk/man/tcl9.0/TkCmd/photo.html] image command for more information regarding image metadata.</p>
<p>This support is enabled, if <b>Img</b> is linked against <b>Tk</b> 8.7 or newer.</p>
<p>The following keys are supported:</p>
<dl> 
<dt><i>DPI</i></dt> 
<dd>Horizontal image resolution in dots per inch as double value. <p>Supported by formats <b>img-bmp</b>, <b>img-jpeg</b>, <b>img-pcx</b>, <b>img-png</b>, <b>img-tiff</b>.</p> </dd> 
<dt><i>aspect</i></dt> 
<dd>Aspect ratio defined as horizontal size divided by vertical size as double value. <p>Supported by formats <b>img-bmp</b>, <b>img-jpeg</b>, <b>img-pcx</b>, <b>img-png</b>, <b>img-tiff</b>.</p> </dd> 
<dt><i>numpages</i></dt> 
<dd>The number of pages in an image file. <p>Supported by formats <b>img-ico</b>, <b>img-tiff</b>.</p> </dd>
</dl>
<p>All formats supporting image resolution (<i>DPI</i> and <i>aspect</i>) have the following format options for writing these values without explicitly setting the metadata dictionary:</p>
<p><b>-resolution</b> <b>-xresolution</b> <b>-yresolution</b>.</p>
<dl> 
<dt>[1]</dt> 
<dd>Option <b>-resolution</b> allows specifying both horizontal and vertical resolution values.</dd> 
<dt>[2]</dt> 
<dd>If not using option <b>-resolution</b>, options <b>-xresolution</b> and <b>-yresolution</b> must both be specified. Otherwise no resolution information is written.</dd> 
<dt>[3]</dt> 
<dd>Resolution values specified with any of the above options overwrite the corresponding metadata dictionary values.</dd> 
<dt>[4]</dt> 
<dd>The resolution values can be specified as double values as documented with function <i>Tk_GetPixels</i> [https://www.tcl.tk/man/tcl9.0/TkLib/GetPixels.html].</dd>
</dl>
<p>Example resolution specifications:</p> <pre>1.0: 1 inch
1i : 1 inch
1c : 1 centimeter
1m : 1 millimeter
1p : 1 point
</pre><p>Example writing PNG image with horizontal resolution of 300 inches and vertical resolution of 200 centimeters:</p><pre>img write out.png -format {png -resolution 300i 200c}
</pre> <h2>VALUE MAPPING</h2>
<p>Some image formats support pixel values greater than storable in 8-bit integers.</p>
<ul> <li>The following formats support 16-bit integer pixel values: <b>img-dted</b>, <b>img-ppm</b> <b>img-raw</b>.</li> <li>The following formats support floating point pixel values: <b>img-flir</b>, <b>img-raw</b>.</li>
</ul>
<p>To map these values to 8-bit integer values as needed for a Tk photo, two different algorithms are implemented in Img:</p>
<p>A simple <i>MinMax</i> algorithm and an advanced <i>Automatic Gain Control (AGC)</i> algorithm using histogram equalization.</p>
<p>The default for all supported formats is to use the <i>MinMax</i> algorithm, which determines the minimum and maximum values of the image automatically.</p> <h2>MATCHING ORDER</h2>
<p>When reading images without specifying the format (using option <b>-format</b>), the match functions of the available formats are tried in reversed order as registered. So, the handlers of the Img package are called before the handlers of the Tk core. The Tk core registers the following handlers: GIF, PNG, PPM, SVG, DEFAULT.</p>
<p>In Tk 8.7 a new format handler structure (<b>Tk_PhotoImageFormatVersion3</b>) was introduced to handle the new metadata information. All old handlers (<b>Tk_PhotoImageFormat</b>) are called before calling the new Format3 handlers.</p>
<p>See manual page of function <i>Tk_CreatePhotoImageFormat</i> [https://www.tcl.tk/man/tcl9.0/TkLib/CrtPhImgFmt.html] for a detailed description of the handler struture and matching functions.</p>
<p>The resulting matching order is best explained by an example:</p> <pre>package require Tk
package require Img
package require img::raw     <i>(Format2 Img handler)</i>
</pre><p>Note, that the <b>package require Img</b> command actually calls the following statements:</p><pre>package require img::window  <i>(Format2 Img handler)</i>
package require img::tga     <i>(Format2 Img handler)</i>
package require img::ico     <i>(Format3 Img handler)</i>
package require img::pcx     <i>(Format3 Img handler)</i>
package require img::sgi     <i>(Format2 Img handler)</i>
package require img::sun     <i>(Format2 Img handler)</i>
package require img::xbm     <i>(Format2 Img handler)</i>
package require img::xpm     <i>(Format2 Img handler)</i>
package require img::jpeg    <i>(Format3 Img handler)</i>
package require img::png     <i>(Format3 Img handler)</i>
package require img::tiff    <i>(Format3 Img handler)</i>
package require img::bmp     <i>(Format3 Img handler)</i>
package require img::ppm     <i>(Format2 Img handler)</i>
</pre><p>The order of calling the match functions is therefore as follows:</p><pre>Match format raw       <i>(Format2 Img handler)</i>
Match format ppm       <i>(Format2 Img handler)</i>
Match format xpm       <i>(Format2 Img handler)</i>
Match format xbm       <i>(Format2 Img handler)</i>
Match format sun       <i>(Format2 Img handler)</i>
Match format sgi       <i>(Format2 Img handler)</i>
Match format tga       <i>(Format2 Img handler)</i>
Match format window    <i>(Format2 Img handler)</i>
Match format svg       <i>(Format2 Tk handler)</i>
Match format ppm       <i>(Format2 Tk handler)</i>
Match format default   <i>(Format2 Tk handler)</i>
Match format bmp       <i>(Format3 Img handler)</i>
Match format tiff      <i>(Format3 Img handler)</i>
Match format png       <i>(Format3 Img handler)</i>
Match format jpeg      <i>(Format3 Img handler)</i>
Match format pcx       <i>(Format3 Img handler)</i>
Match format ico       <i>(Format3 Img handler)</i>
Match format png       <i>(Format3 Tk handler)</i>
Match format gif       <i>(Format3 Tk handler)</i>
</pre> <h2>SEE ALSO</h2>
<p>img, img-bmp, img-dted, img-flir, img-gif, img-ico, img-jpeg, img-pcx, img-pixmap, img-png, img-ppm, img-ps, img-raw, img-sgi, img-sun, img-tga, img-tiff, img-window, img-xbm, img-xpm</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 1995-2025 Jan Nijtmans &lt;nijtmans@users.sourceforge.net&gt;
Copyright (c) 2002-2025 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
Copyright (c) 2003-2025 Paul Obermeier &lt;obermeier@users.sourceforge.net&gt;
</pre>
