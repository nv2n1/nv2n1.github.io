---
title: "XpmWriteFileFromXpmImage(3)"
name: "xpmwritefilefromxpmimage"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xpmwritefilefromxpmimage/"
description: "XpmWrite – write an XPM file"
---

<p>XpmWrite – write an XPM file</p>
 <h2>SYNOPSIS</h2>
<pre><code>int XpmWriteFileFromPixmap(Display *display, char *filename,
Pixmap pixmap, Pixmap shapemask, XpmAttributes *attributes);
int XpmWriteFileFromImage(Display *display , char *filename,
XImage *image, XImage *shapeimage, XpmAttributes *attributes);
int XpmWriteFileFromData(char *filename, char **data);
int XpmWriteFileFromXpmImage(char *filename, XpmImage *image,
XImage *shapeimage, XpmInfo *info);
int XpmWriteFileFromBuffer(char *filename, char *buffer);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>display</i></dt> 
<dd>Specifies the connection to the X server.</dd> 
<dt><i>filename</i></dt> 
<dd>Specifies the file name to use.</dd> 
<dt><i>pixmap</i></dt> 
<dd>Specifies the pixmap.</dd> 
<dt><i>shapemask</i></dt> 
<dd>Specifies the shape mask pixmap.</dd> 
<dt><i>attributes</i></dt> 
<dd>Specifies the location of a structure containing information (or NULL).</dd> 
<dt><i>data</i></dt> 
<dd>Specifies the data array to read.</dd> 
<dt><i>image</i></dt> 
<dd>Specifies the image.</dd> 
<dt><i>info</i></dt> 
<dd>Specifies the location of a structure to get information from (or NULL).</dd> 
<dt><i>buffer</i></dt> 
<dd>Specifies the buffer to read.  </dd>
</dl> <h2>DESCRIPTION</h2> <h3>XpmWriteFileFromImage</h3>
<p>The <b>XpmWriteFileFromImage</b>() function writes an <i>image and its possible</i> <i>shapeimage</i> out to a file in the XPM format. If the file cannot be opened, it returns <b>XpmOpenFailed</b>. If insufficient working storage is allocated, it returns <b>XpmNoMemory</b>. If no error occurs then it returns <b>XpmSuccess</b>. If the passed XpmAttributes structure pointer is not NULL, <b>XpmWriteFileFromImage</b>() looks for the following attributes: XpmColormap, XpmHotspot, XpmCharsPerPixel, XpmRgbFilename, and XpmExtensions. As a backward compatibility feature, <b>XpmWriteFileFromImage</b>() also looks for the XpmInfos attributes. If the filename contains an extension such as “.xpm”, in order to get a valid C variable name, the dot character is replaced by an underscore ’_’ when writing out. As a backward compatibility feature, if the XpmInfos attributes are defined it writes out possible stored information such as comments, color defaults and symbol. Finally, if the XpmRgbFilenameattribute is defined, <b>XpmWriteFileFromImage</b>() searches for color names in this file and if found writes them out instead of the rgb values.</p>
<p>In addition on systems which support such features if the given file name ends with ’.Z’ or ’.gz’ it is assumed to be a compressed file. Then, <b>XpmWriteFileFromImage</b>() writes to a piped compress or gzip process. And if instead of a file name, NULL is passed to <b>XpmWriteFileFromImage</b>(), it writes to the standard output.</p>
 <h3>XpmWriteFileFromPixmap</h3>
<p>To write out a Pixmap to an XPM file, use <b>XpmWriteFileFromPixmap</b>().</p>
<p>If the passed XpmAttributes structure pointer is not NULL, <b>XpmWriteFileFromPixmap</b>() looks for the following attributes: XpmSize. If they are not defined it performs an XGetGeometry operation. Then it uses XGetImage to get from the given pixmaps the related X images which are passed to <b>XpmWriteFileFromImage</b>(). Finally <b>XpmWriteFileFromPixmap</b>() destroys the created images using XDestroyImage. The <b>XpmWriteFileFromPixmap</b>() function returns the same errors as <b>XpmWriteFileFromImage</b>().</p>
 <h3>XpmWriteFileFromData</h3>
<p><b>XpmWriteFileFromData</b>() writes an XPM data array to an XPM file.</p>
<p><b>XpmWriteFileToData</b>() returns <b>XpmOpenFailed</b> if it cannot open the file, <b>XpmFileInvalid</b> if this is not a valid XPM data, and <b>XpmSuccess</b> otherwise.</p>
 <h3>XpmWriteFileFromXpmImage</h3>
<p>To write out an XpmImage to an XPM file, use <b>XpmWriteFileFromXpmImage</b>(). The <b>XpmWriteFileFromXpmImage</b>() function writes an image out to a file in the XPM format. If the file cannot be opened, it returns <b>XpmOpenFailed</b>. If insufficient working storage is allocated, it returns <b>XpmNoMemory</b>. If no error occurs then it returns <b>XpmSuccess</b>. If the passed XpmInfo structure pointer is not NULL, <b>XpmWriteFileFromXpmImage</b>() looks for the following attributes: XpmComments, XpmExtensions, and XpmHotspot, and writes the related information out as well. In addition on systems which support such features if the given file name ends with ’.Z’ or ’.gz’ it is assumed to be a compressed file. Then, <b>XpmWriteFileFromXpmImage</b>() writes to a piped compress or gzip process. And if instead of a file name, NULL is passed to <b>XpmWriteFileFromXpmImage</b>(), it writes to the standard output.</p>
 <h3>XpmWriteFileFromBuffer</h3>
<p><b>XpmWriteFileFromBuffer</b>() writes a XPM buffer to a file. <b>XpmWriteFileFromBuffer</b>() returns <b>XpmOpenFailed</b> if it cannot open the file, and <b>XpmSuccess</b> otherwise.</p>
<p>As a convenience, the <b>XpmReadFileToBuffer</b>() and <b>XpmWriteFileFromBuffer</b>() functions are provided to copy a file to a buffer and to write a file from a buffer. Thus for instance one may decide to use <b>XpmCreateBufferFromPixmap</b>(), <b>XpmWriteFileFromBuffer</b>(), and <b>XpmFree</b>() instead of <b>XpmWriteFileFromPixmap</b>(). On some systems this may lead to a performance improvement, since the parsing will be performed in memory, but it uses more memory.</p>

 <h2>SEE ALSO</h2>
<p><b>XpmRead</b>(3)</p>
