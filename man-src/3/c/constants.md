---
title: "constants(3)"
name: "constants"
section: "3"
letter: "c"
url: "/docs/linux/man/3-constants/"
description: "math::constants – Mathematical and numerical constants"
---

<p>math::constants – Mathematical and numerical constants</p> <h2>SYNOPSIS</h2>
<p>package require Tcl ?8.3?</p><p>package require math::constants ?1.0.4?</p><p>::math::constants::constants args</p><p>::math::constants::print-constants args</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package defines some common mathematical and numerical constants. By using the package you get consistent values for numbers like pi and ln(10).</p>
<p>It defines two commands:</p>
<ul> <li>One for importing the constants</li> <li>One for reporting which constants are defined and what values they actually have.</li>
</ul>
<p>The motivation for this package is that quite often, with (mathematical) computations, you need a good approximation to, say, the ratio of degrees to radians. You can, of course, define this like:</p> <pre>    variable radtodeg [expr {180.0/(4.0*atan(1.0))}]
</pre><p>and use the variable radtodeg whenever you need the conversion.</p><p>This has two drawbacks:</p>
<ul> <li>You need to remember the proper formula or value and that is error-prone.</li> <li>Especially with the use of mathematical functions like <i>atan</i> you assume that they have been accurately implemented. This is seldom or never the case and for each platform you can get subtle differences.</li>
</ul>
<p>Here is the way you can do it with the <i>math::constants</i> package:</p> <pre>    package require math::constants
    ::math::constants::constants radtodeg degtorad
</pre><p>which creates two variables, radtodeg and (its reciprocal) degtorad in the calling namespace.</p><p>Constants that have been defined (their values are mostly taken from mathematical tables with more precision than usually can be handled) include:</p>
<ul> <li>basic constants like pi, e, gamma (Euler's constant)</li> <li>derived values like ln(10) and sqrt(2)</li> <li>purely numerical values such as 1/3 that are included for convenience and for the fact that certain seemingly trivial computations like:</li>
</ul> <pre>    set value [expr {3.0*$onethird}]
</pre> <dl> 
 
<dd>give <i>exactly</i> the value you expect (if IEEE arithmetic is available).</dd>
</dl>
<p>The full set of named constants is listed in section <b>Constants</b>.</p> <h2>PROCEDURES</h2>
<p>The package defines the following public procedures:</p>
<dl> 
<dt><b>::math::constants::constants</b> <i>args</i></dt> 
<dd>Import the constants whose names are given as arguments  </dd> 
<dt><b>::math::constants::print-constants</b> <i>args</i></dt> 
<dd>Print the constants whose names are given as arguments on the screen (name, value and description) or, if no arguments are given, print all defined constants. This is mainly a convenience procedure.</dd>
</dl> <h2>CONSTANTS</h2>
<dl> 
<dt><b>pi</b></dt> 
<dd>Ratio of circle circumference to diameter</dd> 
<dt><b>e</b></dt> 
<dd>Base for natural logarithm</dd> 
<dt><b>ln10</b></dt> 
<dd>Natural logarithm of 10</dd> 
<dt><b>phi</b></dt> 
<dd>Golden ratio</dd> 
<dt><b>gamma</b></dt> 
<dd>Euler's constant</dd> 
<dt><b>sqrt2</b></dt> 
<dd>Square root of 2</dd> 
<dt><b>thirdrt2</b></dt> 
<dd>One-third power of 2</dd> 
<dt><b>sqrt3</b></dt> 
<dd>Square root of 3</dd> 
<dt><b>radtodeg</b></dt> 
<dd>Conversion from radians to degrees</dd> 
<dt><b>degtorad</b></dt> 
<dd>Conversion from degrees to radians</dd> 
<dt><b>onethird</b></dt> 
<dd>One third (0.3333....)</dd> 
<dt><b>twothirds</b></dt> 
<dd>Two thirds (0.6666....)</dd> 
<dt><b>onesixth</b></dt> 
<dd>One sixth (0.1666....)</dd> 
<dt><b>huge</b></dt> 
<dd>(Approximately) largest number</dd> 
<dt><b>tiny</b></dt> 
<dd>(Approximately) smallest number not equal zero</dd> 
<dt><b>eps</b></dt> 
<dd>Smallest number such that 1+eps != 1</dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>math :: constants</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>constants, degrees, e, math, pi, radians</p> <h2>CATEGORY</h2>
<p>Mathematics</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2004 Arjen Markus &lt;arjenmarkus@users.sourceforge.net&gt;
</pre>
