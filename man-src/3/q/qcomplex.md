---
title: "qcomplex(3)"
name: "qcomplex"
section: "3"
letter: "q"
url: "/docs/linux/man/3-qcomplex/"
description: "math::complexnumbers – Straightforward complex number package"
---

<p>math::complexnumbers – Straightforward complex number package</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require math::complexnumbers ?1.0.3?</p><p>::math::complexnumbers::+ z1 z2</p><p>::math::complexnumbers::- z1 z2</p><p>::math::complexnumbers::* z1 z2</p><p>::math::complexnumbers::/ z1 z2</p><p>::math::complexnumbers::conj z1</p><p>::math::complexnumbers::real z1</p><p>::math::complexnumbers::imag z1</p><p>::math::complexnumbers::mod z1</p><p>::math::complexnumbers::arg z1</p><p>::math::complexnumbers::complex real imag</p><p>::math::complexnumbers::tostring z1</p><p>::math::complexnumbers::exp z1</p><p>::math::complexnumbers::sin z1</p><p>::math::complexnumbers::cos z1</p><p>::math::complexnumbers::tan z1</p><p>::math::complexnumbers::log z1</p><p>::math::complexnumbers::sqrt z1</p><p>::math::complexnumbers::pow z1 z2</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The mathematical module <i>complexnumbers</i> provides a straightforward implementation of complex numbers in pure Tcl. The philosophy is that the user knows he or she is dealing with complex numbers in an abstract way and wants as high a performance as can be had within the limitations of an interpreted language.</p>
<p>Therefore the procedures defined in this package assume that the arguments are valid (representations of) &quot;complex numbers&quot;, that is, lists of two numbers defining the real and imaginary part of a complex number (though this is a mere detail: rely on the <i>complex</i> command to construct a valid number.)</p>
<p>Most procedures implement the basic arithmetic operations or elementary functions whereas several others convert to and from different representations:</p>
 <pre>    set z [complex 0 1]
    puts &quot;z = [tostring $z]&quot;
    puts &quot;z**2 = [* $z $z]
</pre><p>would result in:</p><pre>    z = i
    z**2 = -1
</pre> <h2>AVAILABLE PROCEDURES</h2>
<p>The package implements all or most basic operations and elementary functions.</p>
<p><i>The arithmetic operations are:</i></p>
<dl> 
<dt><b>::math::complexnumbers::+</b> <i>z1</i> <i>z2</i></dt> 
<dd>Add the two arguments and return the resulting complex number</dd>
</dl> <dl> 
<dt>complex <i>z1</i> (in)</dt> 
<dd>First argument in the summation</dd> 
<dt>complex <i>z2</i> (in)</dt> 
<dd>Second argument in the summation</dd>
</dl> 
<dl> 
<dt><b>::math::complexnumbers::-</b> <i>z1</i> <i>z2</i></dt> 
<dd>Subtract the second argument from the first and return the resulting complex number. If there is only one argument, the opposite of z1 is returned (i.e. -z1)</dd>
</dl> <dl> 
<dt>complex <i>z1</i> (in)</dt> 
<dd>First argument in the subtraction</dd> 
<dt>complex <i>z2</i> (in)</dt> 
<dd>Second argument in the subtraction (optional)</dd>
</dl> 
<dl> 
<dt><b>::math::complexnumbers::*</b> <i>z1</i> <i>z2</i></dt> 
<dd>Multiply the two arguments and return the resulting complex number</dd>
</dl> <dl> 
<dt>complex <i>z1</i> (in)</dt> 
<dd>First argument in the multiplication</dd> 
<dt>complex <i>z2</i> (in)</dt> 
<dd>Second argument in the multiplication</dd>
</dl> 
<dl> 
<dt><b>::math::complexnumbers::/</b> <i>z1</i> <i>z2</i></dt> 
<dd>Divide the first argument by the second and return the resulting complex number</dd>
</dl> <dl> 
<dt>complex <i>z1</i> (in)</dt> 
<dd>First argument (numerator) in the division</dd> 
<dt>complex <i>z2</i> (in)</dt> 
<dd>Second argument (denominator) in the division</dd>
</dl> 
<dl> 
<dt><b>::math::complexnumbers::conj</b> <i>z1</i></dt> 
<dd>Return the conjugate of the given complex number</dd>
</dl> <dl> 
<dt>complex <i>z1</i> (in)</dt> 
<dd>Complex number in question</dd>
</dl> 
<p><i>Conversion/inquiry procedures:</i></p>
<dl> 
<dt><b>::math::complexnumbers::real</b> <i>z1</i></dt> 
<dd>Return the real part of the given complex number</dd>
</dl> <dl> 
<dt>complex <i>z1</i> (in)</dt> 
<dd>Complex number in question</dd>
</dl> 
<dl> 
<dt><b>::math::complexnumbers::imag</b> <i>z1</i></dt> 
<dd>Return the imaginary part of the given complex number</dd>
</dl> <dl> 
<dt>complex <i>z1</i> (in)</dt> 
<dd>Complex number in question</dd>
</dl> 
<dl> 
<dt><b>::math::complexnumbers::mod</b> <i>z1</i></dt> 
<dd>Return the modulus of the given complex number</dd>
</dl> <dl> 
<dt>complex <i>z1</i> (in)</dt> 
<dd>Complex number in question</dd>
</dl> 
<dl> 
<dt><b>::math::complexnumbers::arg</b> <i>z1</i></dt> 
<dd>Return the argument (&quot;angle&quot; in radians) of the given complex number</dd>
</dl> <dl> 
<dt>complex <i>z1</i> (in)</dt> 
<dd>Complex number in question</dd>
</dl> 
<dl> 
<dt><b>::math::complexnumbers::complex</b> <i>real</i> <i>imag</i></dt> 
<dd>Construct the complex number &quot;real + imag*i&quot; and return it</dd>
</dl> <dl> 
<dt>float <i>real</i> (in)</dt> 
<dd>The real part of the new complex number</dd> 
<dt>float <i>imag</i> (in)</dt> 
<dd>The imaginary part of the new complex number</dd>
</dl> 
<dl> 
<dt><b>::math::complexnumbers::tostring</b> <i>z1</i></dt> 
<dd>Convert the complex number to the form &quot;real + imag*i&quot; and return the string</dd>
</dl> <dl> 
<dt>float <i>complex</i> (in)</dt> 
<dd>The complex number to be converted</dd>
</dl> 
<p><i>Elementary functions:</i></p>
<dl> 
<dt><b>::math::complexnumbers::exp</b> <i>z1</i></dt> 
<dd>Calculate the exponential for the given complex argument and return the result</dd>
</dl> <dl> 
<dt>complex <i>z1</i> (in)</dt> 
<dd>The complex argument for the function</dd>
</dl> 
<dl> 
<dt><b>::math::complexnumbers::sin</b> <i>z1</i></dt> 
<dd>Calculate the sine function for the given complex argument and return the result</dd>
</dl> <dl> 
<dt>complex <i>z1</i> (in)</dt> 
<dd>The complex argument for the function</dd>
</dl> 
<dl> 
<dt><b>::math::complexnumbers::cos</b> <i>z1</i></dt> 
<dd>Calculate the cosine function for the given complex argument and return the result</dd>
</dl> <dl> 
<dt>complex <i>z1</i> (in)</dt> 
<dd>The complex argument for the function</dd>
</dl> 
<dl> 
<dt><b>::math::complexnumbers::tan</b> <i>z1</i></dt> 
<dd>Calculate the tangent function for the given complex argument and return the result</dd>
</dl> <dl> 
<dt>complex <i>z1</i> (in)</dt> 
<dd>The complex argument for the function</dd>
</dl> 
<dl> 
<dt><b>::math::complexnumbers::log</b> <i>z1</i></dt> 
<dd>Calculate the (principle value of the) logarithm for the given complex argument and return the result</dd>
</dl> <dl> 
<dt>complex <i>z1</i> (in)</dt> 
<dd>The complex argument for the function</dd>
</dl> 
<dl> 
<dt><b>::math::complexnumbers::sqrt</b> <i>z1</i></dt> 
<dd>Calculate the (principle value of the) square root for the given complex argument and return the result</dd>
</dl> <dl> 
<dt>complex <i>z1</i> (in)</dt> 
<dd>The complex argument for the function</dd>
</dl> 
<dl> 
<dt><b>::math::complexnumbers::pow</b> <i>z1</i> <i>z2</i></dt> 
<dd>Calculate &quot;z1 to the power of z2&quot; and return the result</dd>
</dl> <dl> 
<dt>complex <i>z1</i> (in)</dt> 
<dd>The complex number to be raised to a power</dd> 
<dt>complex <i>z2</i> (in)</dt> 
<dd>The complex power to be used</dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>math :: complexnumbers</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>complex numbers, math</p> <h2>CATEGORY</h2>
<p>Mathematics</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2004 Arjen Markus &lt;arjenmarkus@users.sourceforge.net&gt;
</pre>
