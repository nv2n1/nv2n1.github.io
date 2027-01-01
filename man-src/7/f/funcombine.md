---
title: "funcombine(7)"
name: "funcombine"
section: "7"
letter: "f"
url: "/docs/linux/man/7-funcombine/"
description: "FunCombine – Combining Region and Table Filters"
---

<p>FunCombine – Combining Region and Table Filters</p> <h2>SYNOPSIS</h2>
<p>This document discusses the conventions for combining region and table filters, especially with regards to the comma operator.</p><h2>DESCRIPTION</h2>
<p><b>Comma Conventions</b></p>
<p>Filter specifications consist of a series of boolean expressions, separated by commas. These expressions can be table filters, spatial region filters, or combinations thereof. Unfortunately, common usage requires that the comma operator must act differently in different situations. Therefore, while its use is intuitive in most cases, commas can be a source of confusion.</p>
<p>According to long-standing usage in IRAF, when a comma separates two table filters, it takes on the meaning of a boolean <b>and</b>. Thus:</p>

<pre>  foo.fits[pha==1,pi==2]
</pre>
<p>is equivalent to:</p>

<pre>  foo.fits[pha==1 &amp;&amp; pi==2]
</pre>
<p>When a comma separates two spatial region filters, however, it has traditionally taken on the meaning of a boolean <b>or</b>. Thus:</p>

<pre>  foo.fits[circle(10,10,3),ellipse(20,20,8,5)]
</pre>
<p>is equivalent to:</p>

<pre>  foo.fits[circle(10,10,3) ⎪⎪ ellipse(20,20,8,5)]
</pre>
<p>(except that in the former case, each region is given a unique id in programs such as funcnts).</p>
<p>Region and table filters can be combined:</p>

<pre>  foo.fits[circle(10,10,3),pi=1:5]
</pre>
<p>or even:</p>

<pre>  foo.fits[pha==1&amp;&amp;circle(10,10,3),pi==2&amp;&amp;ellipse(20,20,8,5)]
</pre>
<p>In these cases, it is not obvious whether the command should utilize an <b>or</b> or <b>and</b> operator. We therefore arbitrarily chose to implement the following rule:</p>
<ul> <li>if both expressions contain a region, the operator used is <b>or</b>.</li> <li>if one (or both) expression(s) does not contain a region, the operator used is <b>and</b>.</li>
</ul>
<p>This rule handles the cases of pure regions and pure column filters properly. It unambiguously assigns the boolean <b>and</b> to all mixed cases. Thus:</p>

<pre>  foo.fits[circle(10,10,3),pi=1:5]
</pre>
<p>and</p>

<pre>  foo.fits[pi=1:5,circle(10,10,3)]
</pre>
<p>both are equivalent to:</p>

<pre>  foo.fits[circle(10,10,3) &amp;&amp; pi=1:5]
</pre>
<p>[NB: This arbitrary rule <b>replaces the previous arbitrary rule</b> (pre-funtools 1.2.3) which stated:</p>
<ul> <li>if the 2nd expression contains a region, the operator used is <b>or</b>.</li> <li>if the 2nd expression does not contain a region, the operator used is <b>and</b>.</li>
</ul>
<p>In that scenario, the <b>or</b> operator was implied by:</p>

<pre>  pha==4,circle 5 5 1
</pre>
<p>while the <b>and</b> operator was implied by</p>

<pre>  circle 5 5 1,pha==4
</pre>
<p>Experience showed that this non-commutative treatment of the comma operator was confusing and led to unexpected results.]</p>
<p>The comma rule must be considered provisional: comments and complaints are welcome to help clarify the matter. Better still, we recommend that the comma operator be avoided in such cases in favor of an explicit boolean operator.</p> <h2>SEE ALSO</h2>
<p>See funtools(7) for a list of Funtools help pages</p>
