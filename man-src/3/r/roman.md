---
title: "roman(3)"
name: "roman"
section: "3"
letter: "r"
url: "/docs/linux/man/3-roman/"
description: "math::roman – Tools for creating and manipulating roman numerals"
---

<p>math::roman – Tools for creating and manipulating roman numerals</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require math::roman ?1.1?</p><p>::math::roman::toroman i</p><p>::math::roman::tointeger r</p><p>::math::roman::sort list</p><p>::math::roman::expr args</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p><b>::math::roman</b> is a pure-Tcl library for converting between integers and roman numerals. It also provides utility functions for sorting and performing arithmetic on roman numerals.</p>
<p>This code was originally harvested from the Tcler's wiki at http://wiki.tcl.tk/1823 and as such is free for any use for any purpose. Many thanks to the ingeneous folk who devised these clever routines and generously contributed them to the Tcl community.</p>
<p>While written and tested under Tcl 8.3, I expect this library will work under all 8.x versions of Tcl.</p> <h2>COMMANDS</h2>
<dl> 
<dt><b>::math::roman::toroman</b> <i>i</i></dt> 
<dd>Convert an integer to roman numerals. The result is always in upper case. The value zero is converted to an empty string.</dd> 
<dt><b>::math::roman::tointeger</b> <i>r</i></dt> 
<dd>Convert a roman numeral into an integer.</dd> 
<dt><b>::math::roman::sort</b> <i>list</i></dt> 
<dd>Sort a list of roman numerals from smallest to largest.</dd> 
<dt><b>::math::roman::expr</b> <i>args</i></dt> 
<dd>Evaluate an expression where the operands are all roman numerals.</dd>
</dl>
<p>Of these commands both <i>toroman</i> and <i>tointeger</i> are exported for easier use. The other two are not, as they could interfer or be confused with existing Tcl commands.</p> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>math :: roman</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>conversion, integer, roman numeral</p> <h2>CATEGORY</h2>
<p>Mathematics</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2005 Kenneth Green &lt;kenneth.green@gmail.com&gt;
</pre>
