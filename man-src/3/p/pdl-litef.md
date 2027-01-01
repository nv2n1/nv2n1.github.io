---
title: "PDL::LiteF(3)"
name: "pdl-litef"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdl-litef/"
description: "PDL::LiteF – minimum PDL module function loader"
---

<p>PDL::LiteF – minimum PDL module function loader</p> <h2>SYNOPSIS</h2>
<pre><code> use PDL::LiteF; # Is equivalent to the following:
   use PDL::Core;
   use PDL::Ops;
   use PDL::Primitive;
   use PDL::Ufunc;
   use PDL::Basic;
   use PDL::Slices;
   use PDL::Bad;</code></pre><h2>DESCRIPTION</h2>
<p>Loads the smallest possible set of modules for PDL to work, making the functions available in the current namespace. If you want something even smaller see the PDL::Lite module.</p>
<p>Note that unlike PDL, this does <i>not</i> load PDL::Math or PDL::MatrixOps, nor any IO modules.</p>
