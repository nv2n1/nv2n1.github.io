---
title: "PDL::Graphics::TriD::Graph(3)"
name: "pdl-graphics-trid-graph"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdl-graphics-trid-graph/"
description: "PDL::Graphics::TriD::Graph – PDL 3D graph object with axes"
---

<p>PDL::Graphics::TriD::Graph – PDL 3D graph object with axes</p> <h2>SYNOPSIS</h2>
<pre><code>  use PDL::Graphics::TriD;
  use PDL::Graphics::TriD::Graph;
  $g = PDL::Graphics::TriD::Graph-&gt;new;
  $g-&gt;default_axes;
  $g-&gt;add_dataseries(PDL::Graphics::TriD::Lattice-&gt;new($y,$c), "lat0");
  $g-&gt;bind_default("lat0");
  $g-&gt;add_dataseries(PDL::Graphics::TriD::LineStrip-&gt;new($y+pdl(0,0,1),$c), "lat1");
  $g-&gt;bind_default("lat1");
  $g-&gt;scalethings;
  $win = PDL::Graphics::TriD::get_current_window();
  $win-&gt;clear_objects;
  $win-&gt;add_object($g);
  $win-&gt;twiddle;</code></pre>
