---
title: "fuzzy(3)"
name: "fuzzy"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fuzzy/"
description: "math::fuzzy – Fuzzy comparison of floating-point numbers"
---

<p>math::fuzzy – Fuzzy comparison of floating-point numbers</p> <h2>SYNOPSIS</h2>
<p>package require Tcl ?8.3?</p><p>package require math::fuzzy ?0.2?</p><p>::math::fuzzy::teq value1 value2</p><p>::math::fuzzy::tne value1 value2</p><p>::math::fuzzy::tge value1 value2</p><p>::math::fuzzy::tle value1 value2</p><p>::math::fuzzy::tlt value1 value2</p><p>::math::fuzzy::tgt value1 value2</p><p>::math::fuzzy::tfloor value</p><p>::math::fuzzy::tceil value</p><p>::math::fuzzy::tround value</p><p>::math::fuzzy::troundn value ndigits</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The package Fuzzy is meant to solve common problems with floating-point numbers in a systematic way:</p>
<ul> <li>Comparing two numbers that are &quot;supposed&quot; to be identical, like 1.0 and 2.1/(1.2+0.9) is not guaranteed to give the intuitive result.</li> <li>Rounding a number that is halfway two integer numbers can cause strange errors, like int(100.0*2.8) != 28 but 27</li>
</ul>
<p>The Fuzzy package is meant to help sorting out this type of problems by defining &quot;fuzzy&quot; comparison procedures for floating-point numbers. It does so by allowing for a small margin that is determined automatically - the margin is three times the &quot;epsilon&quot; value, that is three times the smallest number <i>eps</i> such that 1.0 and 1.0+$eps canbe distinguished. In Tcl, which uses double precision floating-point numbers, this is typically 1.1e-16.</p> <h2>PROCEDURES</h2>
<p>Effectively the package provides the following procedures:</p>
<dl> 
<dt><b>::math::fuzzy::teq</b> <i>value1</i> <i>value2</i></dt> 
<dd>Compares two floating-point numbers and returns 1 if their values fall within a small range. Otherwise it returns 0.</dd> 
<dt><b>::math::fuzzy::tne</b> <i>value1</i> <i>value2</i></dt> 
<dd>Returns the negation, that is, if the difference is larger than the margin, it returns 1.</dd> 
<dt><b>::math::fuzzy::tge</b> <i>value1</i> <i>value2</i></dt> 
<dd>Compares two floating-point numbers and returns 1 if their values either fall within a small range or if the first number is larger than the second. Otherwise it returns 0.</dd> 
<dt><b>::math::fuzzy::tle</b> <i>value1</i> <i>value2</i></dt> 
<dd>Returns 1 if the two numbers are equal according to [teq] or if the first is smaller than the second.</dd> 
<dt><b>::math::fuzzy::tlt</b> <i>value1</i> <i>value2</i></dt> 
<dd>Returns the opposite of [tge].</dd> 
<dt><b>::math::fuzzy::tgt</b> <i>value1</i> <i>value2</i></dt> 
<dd>Returns the opposite of [tle].</dd> 
<dt><b>::math::fuzzy::tfloor</b> <i>value</i></dt> 
<dd>Returns the integer number that is lower or equal to the given floating-point number, within a well-defined tolerance.</dd> 
<dt><b>::math::fuzzy::tceil</b> <i>value</i></dt> 
<dd>Returns the integer number that is greater or equal to the given floating-point number, within a well-defined tolerance.</dd> 
<dt><b>::math::fuzzy::tround</b> <i>value</i></dt> 
<dd>Rounds the floating-point number off.</dd> 
<dt><b>::math::fuzzy::troundn</b> <i>value</i> <i>ndigits</i></dt> 
<dd>Rounds the floating-point number off to the specified number of decimals (Pro memorie).</dd>
</dl>
<p>Usage:</p> <pre>if { [teq $x $y] } { puts &quot;x == y&quot; }
if { [tne $x $y] } { puts &quot;x != y&quot; }
if { [tge $x $y] } { puts &quot;x &gt;= y&quot; }
if { [tgt $x $y] } { puts &quot;x &gt; y&quot; }
if { [tlt $x $y] } { puts &quot;x &lt; y&quot; }
if { [tle $x $y] } { puts &quot;x &lt;= y&quot; }
set fx      [tfloor $x]
set fc      [tceil  $x]
set rounded [tround $x]
set roundn  [troundn $x $nodigits]
</pre> <h2>TEST CASES</h2>
<p>The problems that can occur with floating-point numbers are illustrated by the test cases in the file &quot;fuzzy.test&quot;:</p>
<ul> <li>Several test case use the ordinary comparisons, and they fail invariably to produce understandable results</li> <li>One test case uses [expr] without braces ({ and }). It too fails.</li>
</ul>
<p>The conclusion from this is that any expression should be surrounded by braces, because otherwise very awkward things can happen if you need accuracy. Furthermore, accuracy and understandable results are enhanced by using these &quot;tolerant&quot; or fuzzy comparisons.</p>
<p>Note that besides the Tcl-only package, there is also a C-based version.</p> <h2>REFERENCES</h2>
<p>Original implementation in Fortran by dr. H.D. Knoble (Penn State University).</p>
<p>P. E. Hagerty, &quot;More on Fuzzy Floor and Ceiling,&quot; APL QUOTE QUAD 8(4):20-24, June 1978. Note that TFLOOR=FL5 took five years of refereed evolution (publication).</p>
<p>L. M. Breed, &quot;Definitions for Fuzzy Floor and Ceiling&quot;, APL QUOTE QUAD 8(3):16-23, March 1978.</p>
<p>D. Knuth, Art of Computer Programming, Vol. 1, Problem 1.2.4-5.</p> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>math :: fuzzy</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>floating-point, math, rounding</p> <h2>CATEGORY</h2>
<p>Mathematics</p>
