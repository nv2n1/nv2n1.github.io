---
title: "isbn(3)"
name: "isbn"
section: "3"
letter: "i"
url: "/docs/linux/man/3-isbn/"
description: "valtype::isbn – Validation for ISBN"
---

<p>valtype::isbn – Validation for ISBN</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require snit 2</p><p>package require valtype::common</p><p>package require valtype::isbn ?1.1?</p><p>valtype::isbn validate value</p><p>valtype::isbn checkdigit value</p><p>valtype::isbn 13of value</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package implements a snit validation type for an ISBN.</p>
<p>A validation type is an object that can be used to validate Tcl values of a particular kind. For example, <b>snit::integer</b>, a validation type defined by the <b>snit</b> package is used to validate that a Tcl value is an integer.</p>
<p>Every validation type has a <b>validate</b> method which is used to do the validation. This method must take a single argument, the value to be validated; further, it must do nothing if the value is valid, but throw an error if the value is invalid:</p> <pre>    valtype::isbn validate .... ;# Does nothing
    valtype::isbn validate .... ;# Throws an error (bad ISBN).
</pre> <p>The <b>validate</b> method will always return the validated value on success, and throw the <b>-errorcode</b> INVALID on error, possibly with additional elements which provide more details about the problem.</p> <h2>API</h2>
<p>The API provided by this package satisfies the specification of snit validation types found in the documentation of <i>Snit's Not Incr Tcl</i>.</p>
<dl> 
<dt><b>valtype::isbn</b> <b>validate</b> <i>value</i></dt> 
<dd>This method validates the <i>value</i> and returns it, possibly in a canonical form, if it passes. If the value does not pass the validation an error is thrown.</dd> 
<dt><b>valtype::isbn</b> <b>checkdigit</b> <i>value</i></dt> 
<dd>This method computes a check digit for the <i>value</i>. Before doing so it is validated, except for a checkdigit. If the value does not pass the validation no check digit is calculated and an error is thrown instead.</dd> 
<dt><b>valtype::isbn</b> <b>13of</b> <i>value</i></dt> 
<dd>This method expects an old-style 10-digit ISBN and returns the canonical modern 13-digit ISBN. This is used by <b>validate</b> to canonicalize the input, so that all parts of the system after the validation can expect to work with modern 13-digit ISBNs.</dd>
</dl> <h2>ERROR CODES</h2>
<p>As said in the package description, the errors thrown by the commands of this package in response to input validation failures use the <b>-errorcode</b> INVALID to distinguish themselves from package internal errors.</p>
<p>To provide more detailed information about why the validation failed the <b>-errorCode</b> goes actually beyond that. First, it will contain a code detailing the type itself. Here this is <b>ISBN</b>. This is then followed by values detailing the reason for the failure. The full set of <b>-errorCode</b>s which can be thrown by this package are:</p>
<dl> 
<dt>INVALID ISBN CHARACTER</dt> 
<dd>The input value contained one or more bad characters, i.e. characters which must not occur in the input for it to be an ISBN.</dd> 
<dt>INVALID ISBN CHECK-DIGIT</dt> 
<dd>The check digit of the input value is wrong. This usually signals a data-entry error, with digits transposed, forgotten, etc. Of course, th input may be an outright fake too.</dd> 
<dt>INVALID ISBN LENGTH</dt> 
<dd>The input value is of the wrong length to be an ISBN.</dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>valtype</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>Book Number, Checking, EAN, EAN13, European Article Number, ISBN, International Article Number, International Standard Book Number, Testing, Type checking, Validation, Value checking, isA</p> <h2>CATEGORY</h2>
<p>Validation, Type checking</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2011 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
