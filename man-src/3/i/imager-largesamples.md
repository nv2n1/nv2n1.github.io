---
title: "Imager::LargeSamples(3)"
name: "imager-largesamples"
section: "3"
letter: "i"
url: "/docs/linux/man/3-imager-largesamples/"
description: "Imager::LargeSamples – track/document large sample support"
---

<p>Imager::LargeSamples – track/document large sample support</p> <h2>SYNOPSIS</h2>
<pre><code>  # make a large sample image
  my $im = Imager-&gt;new(..., bits =&gt; 16);
  # call some method
  my $result = $im-&gt;$method(...);
  # was the image modified at its full sample size</code></pre><h2>DESCRIPTION</h2>
<p>Imager has had in-memory support for large samples for years now, but many methods still don't work at the higher sample size when supplied with a large sample image.</p>
<p>This document will track which methods support large samples and which don't, for future improvements.</p> <h2>Support by method</h2>
<pre>  Method       Support    Notes
  ------       -------    -----
  arc          Partial    [1]
  box          Partial    [2]
  circle       Partial    [1]
  convert      Full
  copy         Full
  crop         Full
  difference   Full
  filter       Partial    Depends on the filter.
  flip         Full
  flood_fill   Partial    [1]
  getpixel     Full
  getsamples   Full
  getscanline  Full
  map          None
  masked       Full
  matrix_transform
               Full
  paste        Full
  polygon      Partial    [1]
  polyline     None
  read         Partial    See L&lt;File format large sample support&gt;
  read_multi   Partial    See L&lt;File format large sample support&gt;
  rotate       Full
  rubthrough   Full
  scale        Partial    Some qtypes support large samples
  scaleX       None
  scaleY       None
  setpixel     Full
  setscanline  Full
  string       Full       Preserves large samples, but most font drivers
                          generate 8 or fewer bits of levels of coverage.
  transform    None
  transform2   None
  write        Partial    See L&lt;File format large sample support&gt;
  write_multi  Partial    See L&lt;File format large sample support&gt;
</pre>
<p>[1] filling an area using the fill parameter works at the full depth of the image, using filled =&gt; 1 and color works at 8-bits/sample</p>
<p>[2] <b>box()</b> will fill the area at the supplied color, but outline at 8-bits/sample.</p> <h2>File format large sample support</h2>
<pre>  Format    Format samples    Imager support
  ------    --------------    --------------
  BMP       8                 8
  GIF       8                 8
  ICO       8                 8
  JPEG      8, 12             8
  PBM       1                 1
  PGM/PPM   1-16              read any, writes 8, 16
  PNG       1, 2, 4, 8, 16    1, 2, 4, 8 paletted
                              1, 8, 16 gray (1 for is_monochrome() images)
                              8, 16 RGB
  RAW                         8
  SGI       8, 16             8, 16
  TGA       8                 8
  TIFF      (many)            read/write 8, 16, 32 contig rgb/grey images
                              read/write bi-level
                              read/write 4/8 paletted images
</pre> <h2>Filter larger sample support</h2>
<pre>  Filter      Large sample support
  ------      --------------------
  autolevels      No
  bumpmap         No
  bumpmap_complex No
  contrast        No
  conv            Yes
  fountain        Yes
  gaussian        Yes
  gradgen         No
  hardinvert      Yes
  mosaic          No
  postlevels      No
  radnoise        No
  turbnoise       No
  unsharpmask     Yes
  watermark       No
</pre> <h2>AUTHOR</h2>
<p>Tony Cook &lt;tonyc@cpan.org&gt;</p>
