---

title: "eom(1)"
name: "eom"
section: "1"
letter: "e"
url: "/docs/linux/man/1-eom/"
description: "eom – The Eye of MATE Image Viewer"
---

<p>eom – The Eye of MATE Image Viewer</p> <h2>SYNOPSIS</h2>
<pre><code>eom [--fullscreen] [--disable-image-collection] [--slide-show] [--new instance] [FILES...]</code></pre><h2>DESCRIPTION</h2>
<p><b>eom</b> or the Eye of MATE is the official image viewer for the MATE Desktop Environment. It aims to be simplistic, lightweight, and easy to use. The Eye of MATE may also be used to perform basic tasks like image flipping and rotation.</p>
<p>Eye of MATE features a flexible plugin system which can be used to dynamically add new advanced features to <b>eom</b> itself. <b>eom</b> uses the gdk-pixbuf library, it can handle large images, zoom, and scroll with low memory usage.</p>
<p>This manual page briefly documents the <b>eom</b> command.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>filename(s)...</b></dt> 
<dd>Specifies the image to open when <b>eom</b> starts. If this is not specified, <b>eom</b> will start with a blank window and you may open a file from the menu or by using the shortcut CTRL+O. <b>eom</b> also supports handling of remote files.</dd> 
<dt><b>--display=DISPLAY</b></dt> 
<dd>X display to use.</dd> 
<dt><b>-f, --fullscreen</b></dt> 
<dd>Start <b>eom</b> in fullscreen mode.</dd> 
<dt><b>-c, --disable-image-collection</b></dt> 
<dd>Disable image collection viewer.</dd> 
<dt><b>-s, --slide-show</b></dt> 
<dd>Open in slideshow mode.</dd> 
<dt><b>-n, --new-instance</b></dt> 
<dd>Start a new instance instead of reusing an existing window.</dd> 
<dt><b>--version</b></dt> 
<dd>Output version information and exit.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Print standard command line options.</dd> 
<dt><b>--help-all</b></dt> 
<dd>Print all command line options.</dd>
</dl>
<p>This program also accepts the standard GTK options.</p> <h2>EXAMPLES</h2>
<p><b>eom -f http://mate-desktop.org/assets/img/icons/mate.png</b></p>
<p>Open the referenced file in fullscreen mode.</p>
<p><b>eom -s /usr/share/eom/icons/hicolor/scalable/actions</b></p>
<p>Open the images in the referenced directory in slideshow mode.</p> <h2>BUGS</h2> <h3>Should you encounter any bugs, they may be reported at:</h3>
<p>http://github.com/mate-desktop/eom/issues</p> <h2>AUTHORS</h2> <h3>This Manual Page has been written for the MATE Desktop Environment by:</h3>
<p>Scott Balneaves &lt;sbalneav@mate-desktop.org&gt; (2013) Adam Erdman &lt;hekel@archlinux.info&gt; (2014)</p> <h2>SEE ALSO</h2> <h3>Eye of MATE documentation can be found from the &quot;Help&quot; menu, or by pressing the F1 key.</h3>
<p>Further information may also be available at: http://wiki.mate-desktop.org/docs</p>
