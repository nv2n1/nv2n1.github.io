---
title: "Imager::Filter::Mandelbrot(3)"
name: "imager-filter-mandelbrot"
section: "3"
letter: "i"
url: "/docs/linux/man/3-imager-filter-mandelbrot/"
description: "Imager::Filter::Mandelbrot – filter that renders the Mandelbrot set."
---

<p>Imager::Filter::Mandelbrot – filter that renders the Mandelbrot set.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Imager;
  use Imager::Filter::Mandelbrot;
  $img-&gt;filter(type=&gt;'mandelbrot', ...);</code></pre><h2>DESCRIPTION</h2>
<p>This is a expansion of the &quot;mandelbrot&quot; dynamically loadable filter provided in &quot;dynfilt&quot; in previous releases of Imager.</p>
<p>Valid filter parameters are:</p>
<ul> <li>&quot;minx&quot;, &quot;maxx&quot; - the range of x values to render. Defaults: -2.5, 1.5.</li> <li>&quot;miny&quot;, &quot;maxy&quot; - the range of y values to render. Defaults: -1.5, 1.5</li> <li>&quot;maxiter&quot; - the maximum number of iterations to perform when checking if the sequence tend towards infinity.</li>
</ul> <h2>AUTHOR</h2>
<p>Original by Arnar M. Hrafnkelsson.</p>
<p>Adapted and expanded by Tony Cook &lt;tonyc@cpan.org&gt;</p> <h2>SEE ALSO</h2>
<p>Imager, Imager::Filters.</p>
