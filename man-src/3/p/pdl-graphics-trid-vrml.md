---
title: "PDL::Graphics::TriD::VRML(3)"
name: "pdl-graphics-trid-vrml"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdl-graphics-trid-vrml/"
description: "PDL::Graphics::TriD::VRML – TriD VRML backend"
---

<p>PDL::Graphics::TriD::VRML -- TriD VRML backend</p> <h2>SYNOPSIS</h2>
<pre><code>  BEGIN { $PDL::Graphics::TriD::device = "VRML"; }
  use PDL::Graphics::TriD;
  use PDL::LiteF;
  # set some vrml parameters
  my $set = tridsettings(); # get the defaults
  $set-&gt;browser_com('netscape/unix');
  $set-&gt;compress();
  $set-&gt;file('/www-serv/vrml/dynamic_scene.wrl.gz');
  line3d([$x,$y,$z]); # plot some lines and view the scene with a browser</code></pre><h2>DESCRIPTION</h2>
<p>This module implements the VRML for PDL::Graphics::TriD (the generic 3D plotting interface for PDL). You can use this backend either (a) for generating 3D graphics on your machine which can be directly viewed with a VRML browser or (b) generate dynamic VRML worlds to distribute over the web.</p>
<p>With VRML, you can generate objects for everyone to see with e.g. Silicon Graphics' Cosmo Player. You can find out more about VRML at &quot;http://vrml.sgi.com/&quot; or &quot;http://www.vrml.org/&quot;</p> <h2>BUGS</h2>
<p>Probably incomplete/buggy implementation of some TriD features.</p> <h2>AUTHOR</h2>
<p>Copyright (C) 1997, 1998 Christian Soeller (c.soeller@auckland.ac.nz). All rights reserved. There is no warranty. You are allowed to redistribute this software / documentation under certain conditions. For details, see the file COPYING in the PDL distribution. If this file is separated from the PDL distribution, the copyright notice should be included in the file.</p>
