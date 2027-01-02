---
title: "Imager::Filter::Flines(3)"
name: "imager-filter-flines"
section: "3"
letter: "i"
url: "/docs/linux/man/3-imager-filter-flines/"
description: "Imager::Filter::Flines – dim alternate lines to emulate a video display"
---

<p>Imager::Filter::Flines – dim alternate lines to emulate a video display</p> <h2>SYNOPSIS</h2>
<pre><code>  use Imager;
  use Imager::Filter::Flines;
  $img-&gt;filter(type=&gt;'flines');</code></pre><h2>DESCRIPTION</h2>
<p>This is an adaption of the &quot;flines&quot; dynamically loadable filter provided in dynfilt/ in previous releases of Imager.</p>
<p>This filter has no parameters.</p> <h2>AUTHOR</h2>
<p>Original by Arnar M. Hrafnkelsson.</p>
<p>Adapted by Tony Cook &lt;tonyc@cpan.org&gt;</p> <h2>SEE ALSO</h2>
<p>Imager, Imager::Filters.</p>
