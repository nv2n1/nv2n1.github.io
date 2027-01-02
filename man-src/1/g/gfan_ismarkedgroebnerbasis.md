---
title: "gfan_ismarkedgroebnerbasis(1)"
name: "gfan_ismarkedgroebnerbasis"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gfan_ismarkedgroebnerbasis/"
description: "gfan – tool to compute Gröbner fans and tropical varieties"
---

<p>gfan – tool to compute Gröbner fans and tropical varieties</p> <h2>SYNOPSIS</h2>
<p>gfan_tool [options]</p><p>gfan _tool [options]</p><h2>DESCRIPTION</h2>
<p>Gfan is a software package for computing Gröbner fans and tropical varieties. These are polyhedral fans associated to polynomial ideals. The maximal cones of a Gröbner fan are in bijection with the marked reduced Gröbner bases of its defining ideal. The software computes all marked reduced Gröbner bases of an ideal. Their union is a universal Gröbner basis. The tropical variety of a polynomial ideal is a certain subcomplex of the Gröbner fan. Gfan contains algorithms for computing this complex for general ideals and specialized algorithms for tropical curves, tropical hypersurfaces and tropical varieties of prime ideals. In addition to the above core functions the package contains many tools which are useful in the study of Gröbner bases, initial ideals and tropical geometry.</p>
<p>The complete list of <i>tool</i>s is:</p>
<p>bases, buchberger, combinerays, doesidealcontain, fancommonrefinement, fanhomology, fanlink, fanproduct, fansubfan, genericlinearchange, groebnercone, groebnerfan, homogeneityspace, homogenize, initialforms, interactive, ismarkedgroebnerbasis, krulldimension, latticeideal, leadingterms, list, markpolynomialset, minkowskisum, minors, mixedvolume, overintegers, padic, polynomialsetunion, render, renderstaircase, saturation, secondaryfan, stats, substitute, symmetries, tolatex, topolyhedralfan, tropicalbasis, tropicalbruteforce, tropicalevaluation, tropicalfunction, tropicalhypersurface, tropicalintersection, tropicallifting, tropicallinearspace, tropicalmultiplicity, tropicalrank, tropicalstartingcone, tropicaltraverse, tropicalweildivisor, version.</p>
<p>Below are presented the generic options available with all <i>tool</i>s. For specific options of a given <i>tool</i>, we refer to the help message of that tool.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Display a help message describing the functionality of <b>gfan_</b><i>tool</i> and the available specific options.  </dd> 
<dt><b>--log1, --log2...</b></dt> 
<dd>Tell Gfan how much information to write to standard error while a computation is running. These options are very useful when you wish to know if Gfan is making any progress in its computation.  </dd> 
<dt><b>--stdin <i>value</i></b></dt> 
<dd>Specify a file to use as input instead of reading from the standard input.  </dd> 
<dt><b>--stdout <i>value</i></b></dt> 
<dd>Specify a file to write output to instead of writing to the standard output.  </dd> 
<dt><b>--xml</b></dt> 
<dd>Let polyhedral fans be output in an XML format instead of in the text format. (The XML files are not readable by Gfan.)  </dd>
</dl> <h2>SEE ALSO</h2>
<p>The complete manual of Gfan is available from the website of the project: http://home.imf.au.dk/jensen/software/gfan/gfan.html</p>
