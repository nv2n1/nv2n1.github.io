---
title: "PDL::Graphics::TriD::Objects(3)"
name: "pdl-graphics-trid-objects"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdl-graphics-trid-objects/"
description: "PDL::Graphics::TriD::Objects – Simple Graph Objects for TriD"
---

<p>PDL::Graphics::TriD::Objects – Simple Graph Objects for TriD</p> <h2>SYNOPSIS</h2>
<pre><code>  use PDL::Graphics::TriD::Objects;</code></pre><p>This provides the following class hierarchy:</p><pre><code>  PDL::Graphics::TriD::GObject           (abstract) base class
  ├ PDL::Graphics::TriD::Points          individual points
  ├ PDL::Graphics::TriD::Spheres         fat 3D points :)
  ├ PDL::Graphics::TriD::Lines           separate lines
  ├ PDL::Graphics::TriD::LineStrip       continuous paths
  ├ PDL::Graphics::TriD::STrigrid        polygons
  │ └ PDL::Graphics::TriD::STrigrid_S    polygons with normals
  └ PDL::Graphics::TriD::GObject_Lattice (abstract) base class
    ├ PDL::Graphics::TriD::SCLattice     colored lattice
    ├ PDL::Graphics::TriD::SLattice      ...with color per vertex
    └ PDL::Graphics::TriD::SLattice_S    ...and with normals</code></pre><h2>DESCRIPTION</h2>
<p>This module contains a collection of classes which represent graph objects. It is for internal use and not meant to be used by PDL users. GObjects can be either stand-alone or in Graphs, scaled properly. All the points used by the object must be in the member {Points}. I guess we can afford to force data to be copied (X,Y,Z) -&gt; (Points)...</p> <h2>OBJECTS</h2> <h3>PDL::Graphics::TriD::GObject</h3>
<p>Inherits from base PDL::Graphics::TriD::Object and adds fields Points, Colors and Options.</p>
