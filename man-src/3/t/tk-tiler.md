---
title: "Tk::Tiler(3)"
name: "tk-tiler"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk-tiler/"
description: "Tk::Tiler – Scrollable frame with sub-widgets arranged into rows"
---

<p>Tk::Tiler – Scrollable frame with sub-widgets arranged into rows</p> <h2>SYNOPSIS</h2>
<pre><code>  use Tk::Tiler;
  my $tl = $parent-&gt;Scrolled('Tiler', -columns =&gt; n, -rows =&gt; n);
  my $a  = $tl-&gt;Xxxxx(...);
  my $b  = $tl-&gt;Xxxxx(...);
  my $c  = $tl-&gt;Xxxxx(...);
  $tl-&gt;Manage($a,$b,$c);</code></pre><h2>DESCRIPTION</h2>
<p>Tiler is derived form Tk::Frame. It is a geometry managing widget which accepts widgets to manage. It places the widgets in a grid with as many widgets as possible in a row. All the &quot;slots&quot; in the grid are the same size, which is determined by the largest managed widget.</p>
<p>The grid may be scrolled vertically.</p>
