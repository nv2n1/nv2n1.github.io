---
title: "X11::Protocol::Ext::RENDER(3)"
name: "x11-protocol-ext-render"
section: "3"
letter: "x"
url: "/docs/linux/man/3-x11-protocol-ext-render/"
description: "X11::Protocol::Ext::RENDER – Perl module for the X Rendering Extension"
---

<p>X11::Protocol::Ext::RENDER – Perl module for the X Rendering Extension</p> <h2>SYNOPSIS</h2>
<pre><code>  use X11::Protocol;
  $x = X11::Protocol-&gt;new($ENV{'DISPLAY'});
  $x-&gt;init_extension('RENDER') or die;</code></pre><h2>DESCRIPTION</h2>
<p>The RENDER extension adds a new set of drawing primitives which effectively represent a replacement of the drawing routines in the core protocol, redesigned based on the needs of more modern clients. It adds long-desired features such as subpixel positioning, alpha compositing, direct specification of colors, and multicolored or animated cursors. On the other hand, it omits features that are no longer commonly used: wide lines, arbitrary polygons (only triangles and horizontally-aligned trapezoids are supported), ellipses, bitwise rendering operations, and server-side fonts (in favor of &quot;glyphs&quot; that are rendered on the client side and transmitted once).</p>
<p>As of this writing (early 2004), the specification and implementation both have rough edges, but there are relatively few alternatives for offloading fancy graphics processing to the server, as is necessary over slow links or if the client is written in a slow language. Another possibility you might consider is the 2D subset of OpenGL, though it doesn't yet have an X11::Protocol-compatible interface.</p> <h2>SYMBOLIC CONSTANTS</h2>
<p>This extension adds the constant types 'PictType', 'PictOp', 'SubPixel', 'PolyEdge', and 'PolyMode', with values as defined in the standard.</p> <h2>REQUESTS</h2>
<p>This extension adds several requests, called as shown below:</p>

<pre>  $x-&gt;RenderQueryVersion($major, $minor)
  =&gt;
  ($major, $minor)
  $x-&gt;RenderQueryPictFormats()
  =&gt;
  ([[$id, $type, $depth,
     $red, $red_m, $green, $green_m, $blue, $blue_m,
     $alpha, $alpha_m, $cmap], ...],
   [[$fallback, [$depth, [$visual, $format], ...], ...], ...],
   [$subpixel, ...])
  $x-&gt;RenderQueryPictIndexValues($pict_format)
  =&gt;
  ([$index, $red, $green, $blue, $alpha], ...)
  $x-&gt;RenderQueryFilters($drawable)
  =&gt;
  ([@filters], [@aliases])
  $x-&gt;RenderCreatePicture($picture, $drawable, $format,
                          'attribute' =&gt; $value, ...)
  $x-&gt;RenderChangePicture($picture, 'attribute' =&gt; $value, ...)
  $x-&gt;RenderSetPictureClipRectangles($pic, $x_origin, $y_origin,
                                     [$x, $y, $width, $height], ...)
  $x-&gt;RenderSetPictureTransform($pict, $m11, $m12, $m13,
                                       $m21, $m22, $m23,
                                       $m31, $m32, $m33);
  $x-&gt;RenderSetPictureFilter($pict, $filter, @args)
  $x-&gt;RenderComposite($op, $src, $mask, $dst, $src_x, $src_y,
                      $mask_x, $mask_y, $dst_x, $dst_y,
                      $width, $height)
  $x-&gt;RenderFillRectangles($op, $dst, [$red, $green, $blue, $alpha],
                           [$x, $y, $width, $height], ...)
  $x-&gt;RenderTrapezoids($op, $src, $src_x, $src_y, $dst, $mask_format,
                       [$top, $bottom, $lx1, $ly1, $lx2, $ly2,
                                       $rx1, $ry1, $rx2, $ry2] ,...)
  $x-&gt;RenderTriangles($op, $src, $src_x, $src_y, $dst, $mask_format,
                      [$x1, $y1, $x2, $y2, $x3, $y3])
  $x-&gt;RenderTriStrip($op, $src, $src_x, $src_y, $dst, $mask_format,
                      [$x, $y], [$x, $y], [$x, $y], [$x, $y], ...)
  $x-&gt;RenderTriFan($op, $src, $src_x, $src_y, $dst, $mask_format,
                   [$x, $y], [$x, $y], [$x, $y], [$x, $y], ...)
  $x-&gt;RenderCreateGlyphSet($gsid, $format)
  $x-&gt;RenderReferenceGlyphSet($gsid, $existing)
  $x-&gt;RenderFreeGlyphSet($gsid)
  $x-&gt;RenderAddGlyphs($gsid, [$glyph, $width, $height,
                              $x, $y, $x_off, $y_off, $data], ...)
</pre>
<p>Warning: with some server implementations (including XFree86 through 4.4) passing more than one glyph to AddGlyphs can hang or crash the server. So don't do that.</p>

<pre>  $x-&gt;RenderFreeGylphs($gsid, @glyphs)
  $x-&gt;RenderCompositeGlyphs8($op, $src, $dst, $mask_format, $gsid,
                             $src_x, $src_y,
                             [$delta_x, $delta_y, $str], ...)
  $x-&gt;RenderCompositeGlyphs16($op, $src, $dst, $mask_format, $gsid,
                              $src_x, $src_y,
                              [$delta_x, $delta_y, $str], ...)
  $x-&gt;RenderCompositeGlyphs32($op, $src, $dst, $mask_format, $gsid,
                              $src_x, $src_y,
                              [$delta_x, $delta_y, $str], ...)
</pre>
<p>In these three requests, new GlyphSetIDs can also be interspersed with the array references.</p>

<pre>  $x-&gt;RenderCreateCursor($cid, $source, $hot_x, $hot_y)
  $x-&gt;RenderCreateAnimCursor($cid, [$cursor, $delay], ...)
</pre> <h2>AUTHOR</h2>
<p>Stephen McCamant &lt;SMCCAM@cpan.org&gt;.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), X11::Protocol, <i>The X Rendering Extension (XFree86 draft standard)</i>.</p>
