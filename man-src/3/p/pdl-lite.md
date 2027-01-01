---
title: "PDL::Lite(3)"
name: "pdl-lite"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdl-lite/"
description: "PDL::Lite – minimum PDL module OO loader"
---

<p>PDL::Lite – minimum PDL module OO loader</p> <h2>SYNOPSIS</h2>
<pre><code> use PDL::Lite; # Is equivalent to the following:
   use PDL::Core '';
   use PDL::Ops '';
   use PDL::Primitive '';
   use PDL::Ufunc '';
   use PDL::Basic '';
   use PDL::Slices '';
   use PDL::Bad '';</code></pre><h2>DESCRIPTION</h2>
<p>Loads the smallest possible set of modules for PDL to work, importing only those functions always defined by PDL::Core) into the current namespace (&quot;pdl&quot;, &quot;barf&quot; and &quot;null&quot;). This is the absolute minimum set for PDL.</p>
<p>Access to other functions is by method syntax, viz:</p>

<pre>  $x = PDL-&gt;pdl(1, 2, 3, 4, 5);
  $x-&gt;wibble(42);
</pre>
<p>Note that unlike PDL, this does <i>not</i> load PDL::Math or PDL::MatrixOps, nor any IO modules.</p>
