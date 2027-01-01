---
title: "PDL::Constants(3)"
name: "pdl-constants"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdl-constants/"
description: "PDL::Constants – basic compile time constants for PDL"
---

<p>PDL::Constants -- basic compile time constants for PDL</p> <h2>DESCRIPTION</h2>
<p>This module is used to define compile time constant values for PDL. It uses Perl's constant pragma for simplicity and availability.</p> <h2>SYNOPSIS</h2>
<pre><code> use PDL::Constants qw(PI E);
 print 'PI is ' . PI . "\n";
 print 'E  is ' .  E . "\n";</code></pre><h3>PI</h3><p>The ratio of a circle's circumference to its diameter</p><h3>DEGRAD</h3><pre><code>The number of degrees of arc per radian (180/PI)</code></pre><h3>DEG2RAD</h3><pre><code>The constant to convert degrees of arc into radians (PI/180)
  $radians = DEG2RAD * $degrees;</code></pre><h3>RAD2DEG</h3><pre><code>The constant to convert radians into degrees of arc (180/PI)
  $degrees = RAD2DEG * $radians;</code></pre><h3>E</h3><p>The base of the natural logarithms or Euler's number</p><h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2010 Chris Marshall (chm at cpan dot org).</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See http://dev.perl.org/licenses/ for more information.</p>
