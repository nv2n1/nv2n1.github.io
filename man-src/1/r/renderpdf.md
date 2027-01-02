---
title: "renderpdf(1)"
name: "renderpdf"
section: "1"
letter: "r"
url: "/docs/linux/man/1-renderpdf/"
description: "renderpdf – Applies a renderer to one or more PDF pages"
---

<p>renderpdf – Applies a renderer to one or more PDF pages</p> <h2>SYNOPSIS</h2>
<pre><code> renderpdf [options] infile.pdf [&lt;pagenums&gt;]
 Options:
   -r --renderer=class uses this renderer class (default: CAM::PDF::Renderer::Dump)
   -c --check          validates the page before rendering it
   -d --density=float  sets the X and Y density for the renderer
   -x --xdensity=float sets the X density for the renderer
   -y --ydensity=float sets the Y density for the renderer
   -v --verbose        print diagnostic messages
   -h --help           verbose help message
   -V --version        print CAM::PDF version
 &lt;pagenums&gt; is a comma-separated list of page numbers.
      Ranges like '2-6' allowed in the list
      Example: 4-6,2,12,8-9</code></pre><h2>DESCRIPTION</h2>
<p>Loads and runs the chosen renderer on the specified pages of the PDF. If no pages are specified, all are processed.</p>
<p>The density flags are used for graphical renderers (namely CAM::PDF::Renderer::Text and the like).</p> <h2>SEE ALSO</h2>
<p>CAM::PDF</p>
<p><i>getpdftext</i></p> <h2>AUTHOR</h2>
<p>See CAM::PDF</p>
