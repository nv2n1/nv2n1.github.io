---
title: "tcl_unichariswordchar(3)"
name: "tcl_unichariswordchar"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tcl_unichariswordchar/"
description: "Tcl_UniCharIsAlnum, Tcl_UniCharIsAlpha, Tcl_UniCharIsControl, Tcl_UniCharIsDigit, Tcl_UniCharIsGraph, Tcl_UniCharIsLower, Tcl_UniCharIsPrint, Tcl_UniCharIsPunct, Tcl_UniCharIsSpace, Tcl_UniCharIsUpper, Tcl_UniCharIsWordChar – routines for classification of Tcl_UniChar characters"
---

<p>Tcl_UniCharIsAlnum, Tcl_UniCharIsAlpha, Tcl_UniCharIsControl, Tcl_UniCharIsDigit, Tcl_UniCharIsGraph, Tcl_UniCharIsLower, Tcl_UniCharIsPrint, Tcl_UniCharIsPunct, Tcl_UniCharIsSpace, Tcl_UniCharIsUpper, Tcl_UniCharIsWordChar - routines for classification of Tcl_UniChar characters</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tcl.h&gt;
int
Tcl_UniCharIsAlnum(ch)
int
Tcl_UniCharIsAlpha(ch)
int
Tcl_UniCharIsControl(ch)
int
Tcl_UniCharIsDigit(ch)
int
Tcl_UniCharIsGraph(ch)
int
Tcl_UniCharIsLower(ch)
int
Tcl_UniCharIsPrint(ch)
int
Tcl_UniCharIsPunct(ch)
int
Tcl_UniCharIsSpace(ch)
int
Tcl_UniCharIsUpper(ch)
int
Tcl_UniCharIsWordChar(ch)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>int <i>ch</i> (in)</dt> 
<dd>The Tcl_UniChar to be examined.   </dd>
</dl> <h2>DESCRIPTION</h2>
<p>All of the routines described examine Unicode characters and return a boolean value. A non-zero return value means that the character does belong to the character class associated with the called routine. The rest of this document just describes the character classes associated with the various routines.</p>
 <h2>CHARACTER CLASSES</h2>
<p><b>Tcl_UniCharIsAlnum</b> tests if the character is an alphanumeric Unicode character.</p>
<p><b>Tcl_UniCharIsAlpha</b> tests if the character is an alphabetic Unicode character.</p>
<p><b>Tcl_UniCharIsControl</b> tests if the character is a Unicode control character.</p>
<p><b>Tcl_UniCharIsDigit</b> tests if the character is a numeric Unicode character.</p>
<p><b>Tcl_UniCharIsGraph</b> tests if the character is any Unicode print character except space.</p>
<p><b>Tcl_UniCharIsLower</b> tests if the character is a lowercase Unicode character.</p>
<p><b>Tcl_UniCharIsPrint</b> tests if the character is a Unicode print character.</p>
<p><b>Tcl_UniCharIsPunct</b> tests if the character is a Unicode punctuation character.</p>
<p><b>Tcl_UniCharIsSpace</b> tests if the character is a whitespace Unicode character.</p>
<p><b>Tcl_UniCharIsUpper</b> tests if the character is an uppercase Unicode character.</p>
<p><b>Tcl_UniCharIsWordChar</b> tests if the character is alphanumeric or a connector punctuation mark.</p>
 <h2>KEYWORDS</h2>
<p>unicode, classification</p>
