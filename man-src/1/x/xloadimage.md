---
title: "xloadimage(1)"
name: "xloadimage"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xloadimage/"
description: "xloadimage, xsetbg, xview – load images into an X11 window or onto the root window"
---

<p>xloadimage, xsetbg, xview – load images into an X11 window or onto the root window</p> <h2>SYNOPSIS</h2>
<pre><code>xloadimage [global_options] {[image_options] image ...}
xloadimage [global_options] [image_options] stdin &lt; image</code></pre><h2>DESCRIPTION</h2>
<p><i>Xloadimage</i> displays images in an X11 window, loads them onto the root window, or writes them into a file. Many image types are recognised; use the <i>-supported</i> option to list them.</p>
<p>If the filename <i>stdin</i> or <i>-</i> is given, xloadimage will read the image from standard input if this capability is supported by the loader for that image type (most types do support reading from stdin).</p>
<p>If the destination display cannot support the number of colors in the image, the image will be dithered (monochrome destination) or have its colormap reduced (color destination) as appropriate. This can also be done forcibly with the <i>-halftone</i>, <i>-dither</i>, and <i>-colors</i> options.</p>
<p>A variety of image manipulations can be specified, including gamma correction, brightening, clipping, dithering, depth-reduction, rotation, and zooming. Most of these manipulations have simple implementations; speed was opted for above accuracy.</p>
<p>If you are viewing a large image in a window, the initial window will be at most 90% of the size of the display unless the window manager does not correctly handle window size requests or if you've used the <i>-fullscreen</i> option. You may move the image around in the window by dragging with the first mouse button. The cursor will indicate which directions you may drag, if any. You may exit the window by typing 'q' or '^C' when the keyboard focus is on the window.</p>
<p>If more than one image file is specified on the command line, each image will be shown in order (except if <i>-merge</i> or <i>-goto</i> are being used).</p>
<p>A wide variety of common image manipulations can be done by mixing and matching the available options. See the section entitled <i>HINTS FOR</i> <i>GOOD IMAGE DISPLAYS</i> for some ideas.</p>
<p>The <i>-dump</i> option causes an image to be written to a file rather than displayed after processing. This allows you to read an image, perform a number of processing operations on it, and save the resultant image. This also allows translation from any of the recognised image types into any of the formats that support dumping.</p>
<p><i>Xsetbg</i> is equivalent to <i>xloadimage -onroot -quiet</i> and <i>xview</i> is equivalent to <i>xloadimage -view -verbose</i>.</p> <h2>RESOURCE CLASS</h2>
<p><i>Xloadimage</i> uses the resource class name <i>Xloadimage</i> for window managers which need this resource set. This name changed in version 2.00 and 2.01; some previous versions used the name <i>XLoadImage</i> (which was difficult to predict) or <i>xloadimage</i> (which conflicted with class naming conventions).</p> <h2>GLOBAL OPTIONS</h2>
<p>The following options affect the global operation of <i>xloadimage</i>. They may be specified anywhere on the command line. Additionally the <i>-global</i> option can be used to force an image option to apply to all images.</p>
<dl> 
<dt>-border <i>color</i></dt> 
<dd>This sets the background portion of the window which is not covered by any images to be <i>color</i>.</dd> 
<dt>-configuration</dt> 
<dd>Displays the image path, image suffixes, and supported filters which will be used when looking for and reading images. These are loaded from ~/.xloadimagerc and optionally from a systemwide file (normally /usr/lib/xloadimagerc). This replaces the -path option.</dd> 
<dt>-default</dt> 
<dd>Use the default root weave as the image. This option forces <i>-onroot</i>. If <i>-default</i> is used alone, it is the same as <i>xsetroot</i> with no arguments. If used in conjunction with <i>-tile</i> this option can be used to place images on the default root weave (see <b>EXAMPLES</b> below).</dd> 
<dt>-debug</dt> 
<dd>Talk to the X server in synchronous mode. This is useful for debugging. If an X error is seen while in this mode, a core will be dumped.</dd> 
<dt>-display <i>display_name</i></dt> 
<dd>X11 display name to send the image(s) to.</dd> 
<dt>-dump <i>image_type[,option[=value]]</i> <i>dump_file</i></dt> 
<dd>Rather than displaying the loaded and processed image, dump it into an image file of the specified type. For a list of image types that can be dumped, use the <i>-supported</i> option. Some image types have options that affect the format of the file that's created. See <b>DUMP OPTIONS</b> below. An image can be dumped in any supported dump format regardless of the original image type, so image file type translation is possible using this option.</dd> 
<dt>-fit</dt> 
<dd>Force image to use the default visual and colormap. This is useful if you do not want technicolor effects when the colormap focus is inside the image window, but it may reduce the quality of the displayed image. This is on by default if -onroot or -windowid is specified.</dd> 
<dt>-fork</dt> 
<dd>Fork xloadimage. This causes xloadimage to disassociate itself from the shell. This option automatically turns on -quiet.</dd> 
<dt>-fullscreen</dt> 
<dd>Use the entire screen to display images. If combined with -onroot, the image will be zoomed to fill the entire rootwindow.</dd> 
<dt>-geometry <i>WxH[{+-X}{+-}Y]</i></dt> 
<dd>This sets the size of the window onto which the images are loaded to a different value than the size of the image. When viewing an image in a window, this can be used to reduce the size of the destination window. When loading an image onto the root window, this option controls the size of the pixmap which will be loaded onto the root. If the size is smaller than that of the display, the image will be replicated.</dd> 
<dt>-goto image_name</dt> 
<dd>Forces the next image to be displayed to be the image named <i>image_name</i>. This is useful for generating looped slideshows. If more than one image of the same name as the target exists on the argument list, the first in the argument list is used.</dd> 
<dt>-help [option ...]</dt> 
<dd>Give information on an option or list of options. If no option is given, a simple interactive help facility is invoked.</dd> 
<dt>-identify</dt> 
<dd>Identify the supplied images rather than display them.</dd> 
<dt>-install</dt> 
<dd>Forcibly install the image's colormap when the window is focused. This violates ICCCM standards and only exists to allow operation with naive window managers. Use this option only if your window manager does not install colormaps properly.</dd> 
<dt>-list</dt> 
<dd>List the images which are along the image path.</dd> 
<dt>-onroot</dt> 
<dd>Load image(s) onto the root window instead of viewing in a window. This option automatically sets the -fit option. This is the opposite of <i>-view</i>. <i>XSetbg</i> has this option set by default.</dd> 
<dt>-path</dt> 
<dd>Displays miscellaneous information about the program configuration. This option is obsolete and has been replaced by -configuration.</dd> 
<dt>-pixmap</dt> 
<dd>Force the use of a pixmap as backing-store. This is provided for servers where backing-store is broken (such as some versions of the AIXWindows server). It may improve scrolling performance on servers which provide backing-store.</dd> 
<dt>-private</dt> 
<dd>Force the use of a private colormap. Normally colors are allocated shared unless there are not enough colors available.</dd> 
<dt>-quiet</dt> 
<dd>Forces <i>xloadimage</i> and <i>xview</i> to be quiet. This is the default for <i>xsetbg</i>, but the others like to whistle.</dd> 
<dt>-supported</dt> 
<dd>List the supported image types.</dd> 
<dt>-type <i>type_name</i></dt> 
<dd>Forces <i>xloadimage</i> to try to load the image as a particular file type rather than trying to guess. This often improves load performance noticeably.</dd> 
<dt>-verbose</dt> 
<dd>Causes <i>xloadimage</i> to be talkative, telling you what kind of image it's playing with and any special processing that it has to do. This is the default for <i>xview</i> and <i>xloadimage</i>.</dd> 
<dt>-version</dt> 
<dd>Print the version number and patchlevel of this version of <i>xloadimage</i>.</dd> 
<dt>-view</dt> 
<dd>View image(s) in a window. This is the opposite of <i>-onroot</i> and the default for <i>xview</i> and <i>xloadimage</i>.</dd> 
<dt>-visual <i>visual_name</i></dt> 
<dd>Force the use of a specific visual type to display an image. Normally <i>xloadimage</i> tries to pick the best available image for a particular image type. The available visual types are: DirectColor, TrueColor, PseudoColor, StaticColor, GrayScale, and StaticGray. Nonconflicting names may be abbreviated and case is ignored.</dd> 
<dt>-windowid <i>hex_window_id</i></dt> 
<dd>Sets the background pixmap of a particular window ID. The argument must be in hexadecimal and must be preceded by &quot;0x&quot; (<i>eg</i> -windowid 0x40000b. This is intended for setting the background pixmap of some servers which use untagged virtual roots (<i>eg</i> HP-VUE), but can have other interesting applications.</dd>
</dl> <h2>IMAGE OPTIONS</h2>
<p>The following options may precede each image. These options are local to the image they precede.</p>
<dl> 
<dt>-at <i>X</i>,<i>Y</i></dt> 
<dd>Indicates coordinates to load the image at on the base image. If this is an option to the first image, and the <i>-onroot</i> option is specified, the image will be loaded at the given location on the display background.</dd> 
<dt>-background <i>color</i></dt> 
<dd>Use <i>color</i> as the background color instead of the default (usually white but this depends on the image type) if you are transferring a monochrome image to a color display.</dd> 
<dt>-brighten <i>percentage</i></dt> 
<dd>Specify a percentage multiplier for a color image's colormap. A value of more than 100 will brighten an image, one of less than 100 will darken it.</dd> 
<dt>-center</dt> 
<dd>Center the image on the base image loaded. If this is an option to the first image, and the <i>-onroot</i> option is specified, the image will be centered on the display background.</dd> 
<dt>-clip <i>X</i>,<i>Y</i>,<i>W</i>,<i>H</i></dt> 
<dd>Clip the image before loading it. <i>X</i> and <i>Y</i> define the upper-left corner of the clip area, and <i>W</i> and <i>H</i> define the extents of the area. A zero value for <i>W</i> or <i>H</i> will be interpreted as the remainder of the image.</dd> 
<dt>-colors <i>n</i></dt> 
<dd>Specify the maximum number of colors to use in the image. This is a way to forcibly reduce the depth of an image.</dd> 
<dt>-delay <i>secs</i></dt> 
<dd>Automatically advance to the next image after <i>secs</i> seconds. You may want to use the <i>-global</i> switch with this command to create a slideshow with multiple images.</dd> 
<dt>-dither</dt> 
<dd>Dither a color image to monochrome using a Floyd-Steinberg dithering algorithm. This happens by default when viewing color images on a monochrome display. This is slower than <i>-halftone</i> and affects the image accuracy but usually looks much better.</dd> 
<dt>-foreground <i>color</i></dt> 
<dd>Use <i>color</i> as the foreground color instead of black if you are transferring a monochrome image to a color display. This can also be used to invert the foreground and background colors of a monochrome image.</dd> 
<dt>-gamma <i>display_gamma</i></dt> 
<dd>Specify the gamma correction for the display. The default value is 1.0, a typical display needs 2.0 to 2.5.</dd> 
<dt>-global</dt> 
<dd>Force the following option to apply to all images rather than one specific image. Local image options will temporarily override any option specified with -global.</dd> 
<dt>-gray</dt> 
<dd>Convert an image to grayscale. This is very useful when displaying colorful images on servers with limited color capability. It can also be used to convert a bitmap image into a grayscale image, although the resulting image will be smaller than the original. The optional spelling <i>-grey</i> may also be used.</dd> 
<dt>-halftone</dt> 
<dd>Force halftone dithering of a color image when displaying on a monochrome display. This option is ignored on monochrome images. This dithering algorithm blows an image up by sixteen times; if you don't like this, the <i>-dither</i> option will not blow the image up but will take longer to process and will be less accurate.</dd> 
<dt>-idelay <i>secs</i></dt> 
<dd>This option is no longer supported due to the addition of <i>-global</i>. The same functionality can be had with <i>-delay</i>.</dd> 
<dt>-invert</dt> 
<dd>Inverts a monochrome image. This is shorthand for <i>-foreground</i> <i>white -background black</i>.</dd> 
<dt>-merge</dt> 
<dd>Merge this image onto the base image after local processing. The base image is considered to be the first image specified or the last image that was not preceded by <i>-merge</i>. If used in conjunction with <i>-at</i> and <i>-clip</i>, very complex images can be built up. This option is on by default for all images if the <i>-onroot</i> or <i>-windowid</i> options are specified.</dd> 
<dt>-name <i>image_name</i></dt> 
<dd>Force the next argument to be treated as an image name. This is useful if the name of the image is <i>-dither</i>, for instance.</dd> 
<dt>-newoptions</dt> 
<dd>Reset globally-specified options.</dd> 
<dt>-normalize</dt> 
<dd>Normalise a color image.</dd> 
<dt>-rotate <i>degrees</i></dt> 
<dd>Rotate the image by <i>degrees</i> clockwise. The number must be a multiple of 90.</dd> 
<dt>-shrink</dt> 
<dd>Shrink an image down to fit on the display. This is particularly useful with servers that do not support window sizes larger than the physical screen (eg DECWINDOWS servers).</dd> 
<dt>-smooth</dt> 
<dd>Smooth a color image. This reduces blockiness after zooming an image up. If used on a monochrome image, nothing happens. This option can take awhile to perform, especially on large images. You may specify more than one <i>-smooth</i> option per image, causing multiple iterations of the smoothing algorithm.</dd> 
<dt>-tile</dt> 
<dd>Tile this image (after any necessary merging or tiling) to create a fullscreen image. This is usually used to create a large background image on which to merge other images. <i>-geometry</i> can be used to set the new image size to something other than -fullscreen.</dd> 
<dt>-title <i>title</i></dt> 
<dd>Change the title of the image. This sets the title bar title if displaying in a window or the NIFF file image title if dumping the image.</dd> 
<dt>-xzoom <i>percentage</i></dt> 
<dd>Zoom the X axis of an image by <i>percentage</i>. A number greater than 100 will expand the image, one smaller will compress it. A zero value will be ignored. This option, and the related <i>-yzoom</i> are useful for correcting the aspect ratio of images to be displayed.</dd> 
<dt>-yzoom <i>percentage</i></dt> 
<dd>Zoom the Y axis of an image by <i>percentage</i>. See <i>-xzoom</i> for more information.</dd> 
<dt>-zoom <i>percentage</i></dt> 
<dd>Zoom both the X and Y axes by <i>percentage</i>. See <i>-xzoom</i> for more information. Technically the percentage actually zoomed is the square of the number supplied since the zoom is to both axes, but I opted for consistency instead of accuracy.</dd>
</dl> <h2>EXAMPLES</h2>
<p>To load the rasterfile &quot;my.image&quot; onto the background and replicate it to fill the entire background:</p>
<p>xloadimage -onroot my.image</p>
<p>To center an image on the default root background:</p>
<p>xloadimage -default -tile my.image</p>
<p>If using a monochrome display and a color image you will probably want to dither the image for a cleaner (and faster) display:</p>
<p>xloadimage -default -tile -dither my.image</p>
<p>To load a monochrome image &quot;my.image&quot; onto the background, using red as the foreground color, replicate the image, and overlay &quot;another.image&quot; onto it at coordinate (10,10):</p>
<p>xloadimage -foreground red my.image -at 10,10 another.image</p>
<p>To center the rectangular region from 10 to 110 along the X axis and from 10 to the height of the image along the Y axis:</p>
<p>xloadimage -center -clip 10,10,100,0 my.image</p>
<p>To double the size of an image:</p>
<p>xloadimage -zoom 200 my.image</p>
<p>To halve the size of an image:</p>
<p>xloadimage -zoom 50 my.image</p>
<p>To brighten a dark image:</p>
<p>xloadimage -brighten 150 my.image</p>
<p>To darken a bright image:</p>
<p>xloadimage -brighten 50 my.image</p> <h2>HINTS FOR GOOD IMAGE DISPLAYS</h2>
<p>Since images are likely to come from a variety of sources, they may be in a variety of aspect ratios which may not be supported by your display. The <i>-xzoom</i> and <i>-yzoom</i> options can be used to change the aspect ratio of an image before display. If you use these options, it is recommended that you increase the size of one of the dimensions instead of shrinking the other, since shrinking looses detail. For instance, many GIF and G3 FAX images have an X:Y ratio of about 2:1. You can correct this for viewing on a 1:1 display with either <i>-xzoom 50</i> or <i>-yzoom 200</i> (reduce X axis to 50% of its size and expand Y axis to 200% of its size, respectively) but the latter should be used so no detail is lost in the conversion.</p>
<p>When zooming color images up you can reduce blockiness with <i>-smooth</i>. For zooms of 300% or more, I recommend two smoothing passes (although this can take awhile to do on slow machines). There will be a noticeable improvement in the image.</p>
<p>You can perform image processing on a small portion of an image by loading the image more than once and using the <i>-merge</i>, <i>-at</i> and <i>-clip</i> options. Load the image, then merge it with a clipped, processed version of itself. To brighten a 100x100 rectangular portion of an image located at (50,50), for instance, you could type:</p>
<p>xloadimage my.image -merge -at 50,50 -clip 50,50,100,100 -brighten 150 my.image</p>
<p>If you're using a display with a small colormap to display colorful images, try using the <i>-gray</i> option to convert to grayscale.</p> <h2>PATHS AND EXTENSIONS</h2>
<p>The file ~/.xloadimagerc (and optionally a system-wide file) defines a number of configuration options that affect xloadimage.</p>
<p>This file is split into three section, the <i>path</i> section, the <i>extension</i> section, and the <i>filter</i> section. The sections are identified by typing the section name followed by an equals sign, eg &quot;path =&quot;.</p>
<p>The <i>path</i> statement is used to provide a set of search paths to use when looking for an image of a specified name. Separate each path in the list by whitespace (eg one or more spaces, tabs, or newlines). The path is searched in the order it is specified. For example:</p>

<pre>  path = ~/images /usr/local/images ~fred</pre>
<p>will first look for the image name you specified, then look for the name in ~/images (the tilde is expanded to the value of $HOME), then in /usr/local/images, then in user fred's home directory. This allows easy use of image repositories.</p>
<p>The <i>extension</i> statement is used to provide a set of default extensions to use when looking for an image of a specified name. Separate each extension in the list by whitespace. The extensions are searched in the order in which they are specified. For example:</p>

<pre>  extension = .gif .jpg</pre>
<p>If you have a file named <i>myimage.gif</i> you could specify the name <i>myimage</i> and xloadimage would append the <i>.gif</i> extension automatically.</p>
<p>The <i>filter</i> statement is used to describe filter programs, such as &quot;uncompress&quot;, which are to be applied to image files automatically. You specify one filter program and any number of recognised extensions following the <i>filter</i> keyword. For example:</p>

<pre>  filter = uncompress .Z</pre>
<p>specifies that the program <i>uncompress</i> should be used as a filter whenever an image file has a .Z extension. By default filters are provided for compressed (.Z) files and GNU zip (.gz) files. See the <b>FILTERS</b> section for more information on defining your own filters.</p>
<p>Any text on a line following a hash-mark (#) is ignored; if you wish to use a hash-mark in a path, extension, or filter you can escape it using a backslash (\).</p>
<p>If you wish to include white-space in a filter program name, path, or extension you can enclose the entire text in double-quotes. For example:</p>

<pre>  filter = &quot;gzip -cd&quot; .gz</pre>
<p>Use backslash (\) characters to allow inclusion of double-quote marks or newlines.</p>
<p>The following is a sample ~/.xloadimagerc file:</p>

<pre>  # paths to look for images in
  path = /usr/local/images        # system image repository
        ~/images                 # personal images
        /usr/include/X11/bitmaps # standard X bitmaps
  # default extensions for images
  extension = .csun .msun .sun .face .xbm .bm
  # invoke GNU zip if a .z or .zip extension is found
  filter = &quot;gzip -cd&quot; .z .zip
</pre> <h2>IMAGE TYPES</h2>
<p><i>Xloadimage</i> currently supports many common and some uncommon image types, and can create images in several formats. For a complete list use the <i>-supported</i> option.</p> <h2>DUMPING IMAGES</h2>
<p>Several image dumpers are included that can be used to create a new image after loading and processing. The NIFF (Native Image File Format) is the simplest and creates images that <i>xloadimage</i> can read the fastest; it is essentially a copy of the internal image format.</p>
<p>Some image dumpers allow options that affect the image output. These options are appended to the image type following a comma and are separated by commas. If a value is desired it can be specified following an equals-sign. For example, to create a monochrome JPEG image file with a quality factor of 80, you would use the following command line:</p>

<pre>  xloadimage image_name -dump jpeg,quality=80,grayscale new_image.jpg</pre>
<p>Option names can be abbreviated but if the abbreviation is too short to be unique the option which will be used is indeterminate.</p> <h2>FILTERS</h2>
<p>Xloadimage supports automatic filtering by recognising file extensions. By default &quot;compress&quot; and &quot;gzip&quot; files are recognised and their names passed to appropriate commands to decompress them.</p>
<p>The xloadimage distribution includes a special &quot;smart&quot; uudecoder, called <i>uufilter</i> that can be used to automatically uudecode files for processing. <i>Uufilter</i> ignores extraneous lines in the file so it is particularly useful if the uuencoded file was created by concatenating email or news postings that had headers or line-break indicators included.</p>
<p>To make use of <i>uufilter</i> you can add the following to your <i>.xloadimagerc</i> file:</p>

<pre>  filter = &quot;uufilter -s&quot; .uu .uue</pre><p>The filter will be automatically invoked on any file with a .uu or .uue extension.</p><p>For a list of filters automatically recognised by xloadimage use the <i>-configuration</i> option.</p> <h2>SUPPORTED IMAGE OPTIONS</h2>
<p>The JPEG image dumper supports the following options:</p>
<dl> 
<dt>arithmetic</dt> 
<dd>Use arithmetic encoding.</dd> 
<dt>grayscale</dt> 
<dd>Force a monochrome (grayscale) image to be created given a color image.</dd> 
<dt>nointerleave</dt> 
<dd>Create a non-interleaved file.</dd> 
<dt>optimise</dt> 
<dd>Enable entropy parameter optimisation.</dd> 
<dt>quality</dt> 
<dd>Adjust the quality of the image to be created. The default quality factor is 75; lower values create poorer images.</dd> 
<dt>restart <i>interval</i></dt> 
<dd>Set the restart interval in MCU rows, or MCUs if 'b' follows the interval value.</dd> 
<dt>smooth <i>smoothing_factor</i></dt> 
<dd>Set the smoothing factor. Value should be between 0 and 100, inclusive.</dd>
</dl>
<p>If you are not familiar with the meaning of these options you can ask the Independent JPEG Group (IJG) via email at jpeg@cs.columbia.edu.</p>
<p>The PBM image dumper supports the following options:</p>
<dl> 
<dt>normal</dt> 
<dd>Dump a normal (ascii) PBM/PPM file.</dd> 
<dt>raw</dt> 
<dd>Dump a RawBits format PBM/PPM file. This is the default and results in significantly smaller image files than when using <i>normal</i>.</dd>
</dl>
<p>There is no way to dump a PGM format file or a &quot;compact&quot; PBM format file (sorry).</p>
<p>The TIFF image dumper supports the following options:</p>
<dl> 
<dt>compression</dt> 
<dd>Image data compression technique. Can be one of: <i>none</i> (no compression), <i>rle</i> (CCITT RLE compression), <i>g3fax</i> (CCITT Group 3 FAX compression), <i>g4fax</i> (CCITT Group 4 FAX compression), <i>lzw</i> (Limpel-Ziv-Welsh compression, the default), <i>jpeg</i> (JPEG compression), <i>next</i> (NeXT run-length compression), <i>rlew</i> (CCITT RLEW compression), <i>mac</i> (Macintosh PackBits compression), <i>packbits</i> (same as <i>mac</i>), <i>thunderscan</i> (ThunderScan compression).</dd>
</dl>
<p><i>Xloadimage</i> will save using the MINISBLACK, MINISWHITE, COLORMAP, or RGB photometrics as appropriate for its internal image format. There is no way to specify a particular photometric or any other TIFF fields.</p> <h2>AUTHOR</h2>
<pre>Jim Frost
CenterLine Software
jimf@centerline.com</pre>
<p>For a more-or-less complete list of other contributors (there are a <i>lot</i> of them), please see the README file enclosed with the distribution.</p> <h2>FILES</h2>
<pre>xloadimage              - the image loader and viewer
xsetbg                  - pseudonym which quietly sets the background
xview                   - pseudonym which views in a window
/etc/X11/Xloadimage     - default system-wide configuration file
~/.xloadimagerc         - user's personal configuration file
</pre> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1989, 1993 Jim Frost and others.</p>
<p><i>Xloadimage</i> is copyrighted material with a very loose copyright allowing unlimited modification and distribution if the copyright notices are left intact. Various portions are copyrighted by various people, but all use a modification of the MIT copyright notice. Please check the source for complete copyright information. The intent is to keep the source free, not to stifle its distribution, so please write to me if you have any questions.</p> <h2>BUGS</h2>
<p>Zooming dithered images, especially downwards, is UGLY.</p>
<p>Images can come in a variety of aspect ratios. <i>Xloadimage</i> cannot detect what aspect ratio the particular image being loaded has, nor the aspect ratio of the destination display, so images with differing aspect ratios from the destination display will appear distorted. See <i>HINTS FOR GOOD IMAGE DISPLAYS</i> for more information.</p>
<p>The GIF format allows more than one image to be stored in a single GIF file, but <i>xloadimage</i> will only display the first.</p>
<p>Only GIF87a format is supported.</p>
<p>One of the pseudonyms for <i>xloadimage</i>, <i>xview</i>, is the same name as Sun uses for their SunView-under-X package. This will be confusing if you're one of those poor souls who has to use Sun's XView.</p>
<p>Some window managers do not correctly handle window size requests. In particular, many versions of the twm window manager use the MaxSize hint instead of the PSize hint, causing images which are larger than the screen to display in a window larger than the screen, something which is normally avoided. Some versions of twm also ignore the MaxSize argument's real function, to limit the maximum size of the window, and allow the window to be resized larger than the image. If this happens, <i>xloadimage</i> merely places the image in the upper-left corner of the window and uses the zero-value'ed pixel for any space which is not covered by the image. This behavior is less-than-graceful but so are window managers which are cruel enough to ignore such details.</p>
