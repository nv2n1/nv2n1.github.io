---

title: "eom(1)"
name: "eom"
section: "1"
letter: "e"
url: "/docs/linux/man/1-eom/"
description: "eom – The Eye of MATE Image Viewer"
---

<p> eom &#8211; The Eye of MATE Image Viewer </p>
<h2>SYNOPSIS</h2>
<p> <code>eom [--fullscreen] [--disable-image-collection] [--slide-show] [--new instance] [FILES&#8230;]</code></p>
<h2>DESCRIPTION</h2>
<p> <code>eom</code> or the Eye of MATE is the official image viewer for the MATE Desktop Environment. It aims to be simplistic, lightweight, and easy to use. The Eye of MATE may also be used to perform basic tasks like image flipping and rotation. </p>
<p> Eye of MATE features a flexible plugin system which can be used to dynamically add new advanced features to <code>eom</code> itself. <code>eom</code> uses the gdk-pixbuf library, it can handle large images, zoom, and scroll with low memory usage. </p>
<p> This manual page briefly documents the <code>eom</code> command.</p>
<h2>OPTIONS</h2>
<dl>
<dt><code>filename(s)&#8230;</code></dt>
<dd> Specifies the image to open when <code>eom</code> starts. If this is not specified, <code>eom</code> will start with a blank window and you may open a file from the menu or by using the shortcut CTRL+O. <code>eom</code> also supports handling of remote files.</dd>
<dt><code>--display=DISPLAY</code></dt>
<dd> X display to use.</dd>
<dt><code>-f, --fullscreen</code></dt>
<dd> Start <code>eom</code> in fullscreen mode.</dd>
<dt><code>-c, --disable-image-collection</code></dt>
<dd> Disable image collection viewer.</dd>
<dt><code>-s, --slide-show</code></dt>
<dd> Open in slideshow mode.</dd>
<dt><code>-n, --new-instance</code></dt>
<dd> Start a new instance instead of reusing an existing window.</dd>
<dt><code>--version</code></dt>
<dd> Output version information and exit.</dd>
<dt><code>-h, --help</code></dt>
<dd> Print standard command line options.</dd>
<dt><code>--help-all</code></dt>
<dd> Print all command line options.</dd></dl>
<p> This program also accepts the standard GTK options.</p>
<h2>EXAMPLES</h2>
<p> <code>eom -f <a rel="nofollow" href="http://mate-desktop.org/assets/img/icons/mate.png">http://mate-desktop.org/assets/img/icons/mate.png</a></code></p>
<dl>
<dd> Open the referenced file in fullscreen mode.</dd></dl>
<p> <code>eom -s /usr/share/eom/icons/hicolor/scalable/actions</code></p>
<dl>
<dd> Open the images in the referenced directory in slideshow mode.</dd></dl>
<h2>BUGS</h2>
<h3>Should you encounter any bugs, they may be reported at:</h3>
<p> <a rel="nofollow" href="http://github.com/mate-desktop/eom/issues">http://github.com/mate-desktop/eom/issues</a></p>
<h2>AUTHORS</h2>
<h3>This Manual Page has been written for the MATE Desktop Environment by:</h3>
<p> Scott Balneaves &lt;sbalneav [at] mate-desktop.org&gt; (2013) Adam Erdman &lt;hekel [at] archlinux.info&gt; (2014)</p>
<h2>SEE ALSO</h2>
<h3>Eye of MATE documentation can be found from the Help menu, or by pressing the F1 key.</h3>
<p> Further information may also be available at: <a rel="nofollow" href="http://wiki.mate-desktop.org/docs">http://wiki.mate-desktop.org/docs</a> </p>
