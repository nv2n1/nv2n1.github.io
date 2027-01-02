---
title: "4ti2-normalform(1)"
name: "4ti2-normalform"
section: "1"
letter: "4"
url: "/docs/linux/man/1-4ti2-normalform/"
description: "4ti2 – software package for algebraic, geometric and combinatorial problems on linear spaces"
---

<p>4ti2 – software package for algebraic, geometric and combinatorial problems on linear spaces</p> <h2>SYNOPSIS</h2>
<pre><code>4ti2-circuits
4ti2-genmodel [--quiet] foo.mod
4ti2-gensymm [--quiet] a b c d foo
4ti2-graver [--quiet] foo[|.mat|.lat]
4ti2-groebner [--quiet|-q] [--force|-f] [--saturation|-s] [--project-and-lift|-p] [--normal|-n] [--weighted|-w] [--gebauer-moeller|-g] [--auto-reduce-freq=N|-aN] foo
4ti2-hilbert [--quiet] foo
4ti2-markov [--quiet|-q] foo
4ti2-minimize [--quiet|-q] foo
4ti2-normalform
4ti2-output [--quiet] [--binomials] [--maple] [--0-1] [--transpose] [--degree [N]] [--positive] [--3way a b c] foo
4ti2-ppi
4ti2-qsolve
4ti2-rays
4ti2-walk
4ti2-zbasis
4ti2-zsolve</code></pre><h2>DESCRIPTION</h2>
<p>The software package 4ti2 is a suite of command-line tools for addressing algebraic, geometric and combinatorial problems on linear spaces.</p> <h2>DATA STRUCTURE</h2>
<p>The main concept of 4ti2 remains the same: a project is defined via a file <i>foo[.mat]</i> containing the problem matrix. Related sets such as Graver basis or Markov basis are put into <i>foo.gra</i> and <i>foo.mar</i>, respectively.</p>
<p>Input files and output files usually contain a matrix or a list of vectors (written as a matrix) in a standard encoding such as</p>
<pre>  2 4
  1 1 1 1
  1 2 3 4</pre>
<p>There are only few exceptions, for example in a file <i>foo.vars</i> containing user specified variable names:</p>
<pre>  3
  a b x</pre> <h2>SEE ALSO</h2>
<pre>User's Guide for 4ti2
http://www.4ti2.de/</pre> <h2>AUTHORS</h2>
<pre>Ralf Hemmecke
Raymond Hemmecke
Matthias Koeppe
Peter Malkin
Matthias Walter</pre>
