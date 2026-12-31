---
title: "xmgetpixmap(3)"
name: "xmgetpixmap"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmgetpixmap/"
description: "XmGetPixmap – A pixmap caching function that generates a pixmap, stores it in a pixmap cache, and returns the pixmap \"XmGetPixmap\" \"pixmaps\""
---

<p><b>XmGetPixmap</b> – A pixmap caching function that generates a pixmap, stores it in a pixmap cache, and returns the pixmap &quot;XmGetPixmap&quot; &quot;pixmaps&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
Pixmap XmGetPixmap(
Screen *screen,
char *image_name,
Pixel foreground,
Pixel background);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmGetPixmap</b> uses the parameter data to perform a lookup in the pixmap cache to see if a pixmap has already been generated that matches the data. If one is found, a reference count is incremented and the pixmap is returned. Applications should use <b>XmDestroyPixmap</b> when the pixmap is no longer needed.</p>
<dl> 
<dt><i>screen</i></dt> 
<dd>Specifies the display screen on which the pixmap is to be drawn. The depth of the pixmap is the default depth for this screen.</dd> 
<dt><i>image_name</i></dt> 
<dd>Specifies the name of the image to be used to generate the pixmap</dd> 
<dt><i>foreground</i></dt> 
<dd>Combines the image with the <i>foreground</i> color to create the pixmap if the image referenced is a bit-per-pixel image</dd> 
<dt><i>background</i></dt> 
<dd>Combines the image with the <i>background</i> color to create the pixmap if the image referenced is a bit-per-pixel image</dd>
</dl>
<p>If a pixmap is not found, <i>image_name</i> is used to perform a lookup in the image cache. If an image is found, it is used to generate the pixmap, which is then cached and returned.</p>
<p>If an image is not found, the <i>image_name</i> is used as a filename, and a search is made for an <b>X10</b> or <b>X11</b> bitmap file. If it is found, the file is read, converted into an image, and cached in the image cache. The image is then used to generate a pixmap, which is cached and returned.</p>
<p>If <i>image_name</i> has a leading slash (<b>/</b>), it specifies a full pathname, and <b>XmGetPixmap</b> opens the file as specified. Otherwise, <i>image_name</i> specifies a filename. In this case, <b>XmGetPixmap</b> looks for the file along a search path specified by the <b>XBMLANGPATH</b> environment variable or by a default search path, which varies depending on whether or not the <b>XAPPLRESDIR</b> environment variable is set. The default search path contains a lot of directories. Therefore, <b>XmGetPixmap</b> will need a relatively long time to search through all these directories for pixmaps and bitmaps. Applications that use a lot of pixmaps and bitmaps will probably run more quickly if <b>XBMLANGPATH</b> is set to a short list of directories. In addition to X bitmap files (XBM), Motif also supports XPM (X Pixmap) file formats and, from version 2.3, JPEG and PNG image formats. (Note that support of JPEG and PNG image format is an optional feature of Motif, in order to check if current version supports PNG and JPEG image formats the PNG_SUPPORT and JPEG_SUPPORT macros should be checked correspondingly.) The <b>XBMLANGPATH</b> specifies the path for both XBM, XPM, PNG and JPEG files. Refer to the <b>XmGetPixmapByDepth</b> reference page for further details.</p>
<p>The <b>XBMLANGPATH</b> environment variable specifies a search path for X bitmap files. It can contain the substitution field <b>%B</b>, where the <i>image_name</i> argument to <b>XmGetPixmap</b> is substituted for <b>%B</b>. It can also contain the substitution fields accepted by <b>XtResolvePathname</b>. The substitution field <b>%T</b> is always mapped to <i>bitmaps</i>, and <b>%S</b> is always mapped to NULL.</p>
<p>If <b>XBMLANGPATH</b> is not set but the environment variable <b>XAPPLRESDIR</b> is set, the following pathnames are searched:</p>
<dl> 
<dt> •</dt> 
<dd><b>%B</b></dd> 
<dt> •</dt> 
<dd><b>$XAPPLRESDIR/%L/bitmaps/%N/%B</b></dd> 
<dt> •</dt> 
<dd><b>$XAPPLRESDIR/%l_%t/bitmaps/%N/%B</b></dd> 
<dt> •</dt> 
<dd><b>$XAPPLRESDIR/%l/bitmaps/%N/%B</b></dd> 
<dt> •</dt> 
<dd><b>$XAPPLRESDIR/bitmaps/%N/%B</b></dd> 
<dt> •</dt> 
<dd><b>$XAPPLRESDIR/%L/bitmaps/%B</b></dd> 
<dt> •</dt> 
<dd><b>$XAPPLRESDIR/%l_%t/bitmaps/%B</b></dd> 
<dt> •</dt> 
<dd><b>$XAPPLRESDIR/%l/bitmaps/%B</b></dd> 
<dt> •</dt> 
<dd><b>$XAPPLRESDIR/bitmaps/%B</b></dd> 
<dt> •</dt> 
<dd><b>$HOME/bitmaps/%B</b></dd> 
<dt> •</dt> 
<dd><b>$HOME/%B</b></dd> 
<dt> •</dt> 
<dd><b>/usr/lib/X11/%L/bitmaps/%N/%B</b></dd> 
<dt> •</dt> 
<dd><b>/usr/lib/X11/%l_%t/bitmaps/%N/%B</b></dd> 
<dt> •</dt> 
<dd><b>/usr/lib/X11/%l/bitmaps/%N/%B</b></dd> 
<dt> •</dt> 
<dd><b>/usr/lib/X11/bitmaps/%N/%B</b></dd> 
<dt> •</dt> 
<dd><b>/usr/lib/X11/%L/bitmaps/%B</b></dd> 
<dt> •</dt> 
<dd><b>/usr/lib/X11/%l_%t/bitmaps/%B</b></dd> 
<dt> •</dt> 
<dd><b>/usr/lib/X11/%l/bitmaps/%B</b></dd> 
<dt> •</dt> 
<dd><b>/usr/lib/X11/bitmaps/%B</b></dd> 
<dt> •</dt> 
<dd><b>/usr/include/X11/bitmaps/%B</b></dd>
</dl>
<p>If neither <b>XBMLANGPATH</b> nor <b>XAPPLRESDIR</b> is set, the following pathnames are searched:</p>
<dl> 
<dt> •</dt> 
<dd><b>%B</b></dd> 
<dt> •</dt> 
<dd><b>$HOME/%L/bitmaps/%N/%B</b></dd> 
<dt> •</dt> 
<dd><b>$HOME/%l_%t/bitmaps/%N/%B</b></dd> 
<dt> •</dt> 
<dd><b>$HOME/%l/bitmaps/%N/%B</b></dd> 
<dt> •</dt> 
<dd><b>$HOME/bitmaps/%N/%B</b></dd> 
<dt> •</dt> 
<dd><b>$HOME/%L/bitmaps/%B</b></dd> 
<dt> •</dt> 
<dd><b>$HOME/%l_%t/bitmaps/%B</b></dd> 
<dt> •</dt> 
<dd><b>$HOME/%l/bitmaps/%B</b></dd> 
<dt> •</dt> 
<dd><b>$HOME/bitmaps/%B</b></dd> 
<dt> •</dt> 
<dd><b>$HOME/%B</b></dd> 
<dt> •</dt> 
<dd><b>/usr/lib/X11/%L/bitmaps/%N/%B</b></dd> 
<dt> •</dt> 
<dd><b>/usr/lib/X11/%l_%t/bitmaps/%N/%B</b></dd> 
<dt> •</dt> 
<dd><b>/usr/lib/X11/%l/bitmaps/%N/%B</b></dd> 
<dt> •</dt> 
<dd><b>/usr/lib/X11/bitmaps/%N/%B</b></dd> 
<dt> •</dt> 
<dd><b>/usr/lib/X11/%L/bitmaps/%B</b></dd> 
<dt> •</dt> 
<dd><b>/usr/lib/X11/%l_%t/bitmaps/%B</b></dd> 
<dt> •</dt> 
<dd><b>/usr/lib/X11/%l/bitmaps/%B</b></dd> 
<dt> •</dt> 
<dd><b>/usr/lib/X11/bitmaps/%B</b></dd> 
<dt> •</dt> 
<dd><b>/usr/include/X11/bitmaps/%B</b></dd>
</dl>
<p>These paths are defaults that vendors may change. For example, a vendor may use different directories for <b>/usr/lib/X11</b> and <b>/usr/include/X11</b>.</p>
<p>The following substitutions are used in these paths:</p>
<dl> 
<dt><b>%B</b></dt> 
<dd>The image name, from the <i>image_name</i> argument</dd> 
<dt><b>%N</b></dt> 
<dd>The class name of the application</dd> 
<dt><b>%L</b></dt> 
<dd>The display's language string. This string is influenced by <b>XtSetLanguageProc</b>. The default string is determined by calling setlocale(<b>LC_ALL, NULL</b>).</dd> 
<dt><b>%l_%t</b></dt> 
<dd>The language and territory component of the display's language string</dd> 
<dt><b>%l</b></dt> 
<dd>The language component of the display's language string</dd>
</dl>
<p>The contents of the file must conform to the rules for X11 bitmap files. In other words, Motif can read any X11 conformant bitmap file.</p> <h2>RETURN</h2>
<p>Returns a pixmap when successful; returns <b>XmUNSPECIFIED_PIXMAP</b> if the image corresponding to <i>image_name</i> cannot be found.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmdestroypixmap/">XmDestroyPixmap</a></b>(3), <b><a href="/docs/linux/man/3-xmgetpixmapbydepth/">XmGetPixmapByDepth</a></b>(3), <b><a href="/docs/linux/man/3-xminstallimage/">XmInstallImage</a></b>(3), and <b><a href="/docs/linux/man/3-xmuninstallimage/">XmUninstallImage</a></b>(3).</p>
