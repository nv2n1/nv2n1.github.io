---

title: "gdk-pixbuf-query-loaders(1)"
name: "gdk-pixbuf-query-loaders"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdk-pixbuf-query-loaders/"
description: "gdk-pixbuf-query-loaders – GdkPixbuf loader registration utility"
---

<p>gdk-pixbuf-query-loaders - GdkPixbuf loader registration utility</p> <h2>SYNOPSIS</h2>
<pre><code>gdk-pixbuf-query-loaders [OPTIONS...] [MODULES..]</code></pre><h2>DESCRIPTION</h2>
<p><b>gdk-pixbuf-query-loaders</b> collects information about loadable modules for <b>gdk-pixbuf</b> and writes it to the default cache file location, or to <b>stdout</b>.</p>
<p>If called without arguments, it looks for modules in the <b>gdk-pixbuf</b> loader directory.</p>
<p>If called with arguments, it looks for the specified modules. The arguments may be absolute or relative paths.</p>
<p>Normally, the output of <b>gdk-pixbuf-query-loaders</b> is written to <b>$libdir/gdk-pixbuf-2.0/2.10.0/loaders.cache</b>, where <b>gdk-pixbuf</b> looks for it by default. If it is written to some other location, the environment variable <b>GDK_PIXBUF_MODULE_FILE</b> can be set to point <b>gdk-pixbuf</b> at the file.</p> <h2>OPTIONS</h2>
<p><b>--update-cache</b></p> <p>Writes the output to the default cache location instead of the standard output.</p><h2>ENVIRONMENT</h2>
<p>The environment variable <b>GDK_PIXBUF_MODULEDIR</b> can be used to specify a different loader directory.</p>
<p>The default <b>gdk-pixbuf</b> loader directory is <b>LIBDIR/gdk-pixbuf-2.0/VERSION/loaders</b>, where:</p> <ul> <li><b>LIBDIR</b> is the libdir used when building <b>gdk-pixbuf</b></li> <li><b>VERSION</b> is the ABI version for <b>gdk-pixbuf</b> loaders</li>
</ul>
