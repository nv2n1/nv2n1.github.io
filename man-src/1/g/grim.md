---
title: "grim(1)"
name: "grim"
section: "1"
letter: "g"
url: "/docs/linux/man/1-grim/"
description: "grim – grab images from a Wayland compositor"
---

<p>grim – grab images from a Wayland compositor</p> <h2>SYNOPSIS</h2>
<pre><code>grim [options...] [output-file]</code></pre><h2>DESCRIPTION</h2>
<p>grim is a command-line utility to take screenshots of Wayland desktops. For now it requires support for the screencopy protocol to work. Support for the xdg-output protocol is optional, but improves fractional scaling support.</p>
<p>grim will write an image to <i>output-file</i>, or to a timestamped file name in <b>$GRIM_DEFAULT_DIR</b> if not specified. If <b>$GRIM_DEFAULT_DIR</b> is not set, it falls back first to <b>$XDG_PICTURES_DIR</b> and then to the current working directory. If <i>output-file</i> is <b>-</b>, grim will write the image to the standard output instead.</p> <h2>OPTIONS</h2>
<p><b>-h</b></p>
<p>Show help message and quit.</p>
<p><b>-s</b> &lt;factor&gt;</p>
<p>Set the output image's scale factor to <i>factor</i>. By default, the scale factor is set to the highest of all outputs.</p>
<p><b>-g</b> &quot;&lt;x&gt;,&lt;y&gt; &lt;width&gt;x&lt;height&gt;&quot;</p>
<p>Set the region to capture, in layout coordinates.</p><p>If set to <b>-</b>, read the region from the standard input instead.</p> <p><b>-t</b> &lt;type&gt;</p>
<p>Set the output image's file format to <i>type</i>. By default, the filetype is set to <b>png</b>, valid values are <b>png</b>, <b>jpeg</b> or <b>ppm</b>.</p>
<p><b>-q</b> &lt;quality&gt;</p>
<p>Set the output jpeg's filetype compression rate to <i>quality</i>. By default, the jpeg quality is <b>80</b>, valid values are between 0-100.</p>
<p><b>-l</b> &lt;level&gt;</p>
<p>Set the output PNG's filetype compression level to <i>level</i>. By default, the PNG compression level is 6 on a scale from 0 to 9. Level 9 gives the highest compression ratio, but may be slow; level 1 gives a lower compression ratio, but is faster. Level 0 does no compression at all, and produces very large files; it can be useful when grim is used in a pipeline with other commands.</p>
<p><b>-o</b> &lt;output&gt;</p>
<p>Set the output name to capture.</p>
<p><b>-c</b></p>
<p>Include cursors in the screenshot.</p>
<p><b>-T</b> &lt;identifier&gt;</p>
<p>Set the identifier of a foreign toplevel handle to capture.</p> <h2>AUTHORS</h2>
<p>Maintained by Simon Ser &lt;contact@emersion.fr&gt;, who is assisted by other open-source contributors. For more information about grim development, see &lt;https://gitlab.freedesktop.org/emersion/grim&gt;.</p>
