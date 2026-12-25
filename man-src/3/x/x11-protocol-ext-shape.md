---
title: "X11::Protocol::Ext::SHAPE(3)"
name: "x11-protocol-ext-shape"
section: "3"
letter: "x"
url: "/docs/linux/man/3-x11-protocol-ext-shape/"
description: "X11::Protocol::Ext::SHAPE – Perl module for the X11 Protocol Nonrectangular Window Shape Extension"
---

<p>X11::Protocol::Ext::SHAPE – Perl module for the X11 Protocol Nonrectangular Window Shape Extension</p> <h2>SYNOPSIS</h2>
<pre><code>  use X11::Protocol;
  $x = X11::Protocol-&gt;new($ENV{'DISPLAY'});
  $x-&gt;init_extension('SHAPE') or die;</code></pre><h2>DESCRIPTION</h2>
<p>This module is used by the X11::Protocol module to participate in the shaped window extension to the X protocol, allowing windows to be of any shape, not just rectangles.</p> <h2>SYMBOLIC CONSTANTS</h2>
<p>This extension adds the constant types 'ShapeKind' and 'ShapeOp', with values as defined in the standard.</p> <h2>EVENTS</h2>
<p>This extension adds the event type 'ShapeNotify', with values as specified in the standard. This event is selected using the <b>ShapeSelectInput()</b> request.</p> <h2>REQUESTS</h2>
<p>This extension adds several requests, called as shown below:</p>

<pre>  $x-&gt;ShapeQueryVersion
  =&gt;
  ($major, $minor)
  $x-&gt;ShapeRectangles($dest, $destKind, $op, $xOff, $yOff,
                      $ordering, @rectangles) 
  $x-&gt;ShapeMask($dest, $destKind, $op, $xOff, $yOff, $source)
  $x-&gt;ShapeCombine($dest, $destKind, $op, $xOff, $yOff, $source,
                   $sourceKind)
  $x-&gt;ShapeOffset($dest, $destKind, $xOff, $yOff)
  $x-&gt;ShapeQueryExtents($dest)
  =&gt;
  ($boundingShaped, $clipShaped,
   ($xBoundingShape, $yBoundingShape,
    $widthBoundingShape, $heightBoundingShape)  
   ($xClipShape, $yClipShape, $widthClipShape, $heightClipShape))
  $x-&gt;ShapeSelectInput($window, $enable)  
  $x-&gt;ShapeInputSelected($window)
  =&gt;
  $enable
  $x-&gt;ShapeGetRectangles($window, $kind)
  =&gt;
  ($ordering, [$x, $y, $width, $height], ...)
</pre> <h2>AUTHOR</h2>
<p>Stephen McCamant &lt;SMCCAM@cpan.org&gt;.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), X11::Protocol, <i>Nonrectangular Window Shape Extension (X Consortium Standard)</i>.</p>
