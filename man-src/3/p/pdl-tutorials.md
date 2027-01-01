---
title: "PDL::Tutorials(3)"
name: "pdl-tutorials"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdl-tutorials/"
description: "PDL::Tutorials – A guide to PDL's tutorial documentation."
---

<p>PDL::Tutorials – A guide to PDL's tutorial documentation.</p> <h2>MIGRATION</h2>
<p>These are our migration guides for users familiar with other types of numerical analysis software.</p>
<dl> 
<dt>PDL::Guide::Migration::NumPy</dt> 
<dd>Migration guide for NumPy users. This page explains the key differences between NumPy and PDL from the point of view of a NumPy user.</dd> 
<dt>PDL::Guide::Migration::MATLAB</dt> 
<dd>Migration guide for MATLAB users. This page explains the key differences between MATLAB and PDL from the point of view of a MATLAB user.</dd> 
<dt>PDL::Guide::Migration::Scilab</dt> 
<dd>Migration guide for Scilab users. This page explains the key differences between Scilab and PDL from the point of view of a Scilab user.</dd>
</dl> <h2>FOUNDATION</h2>
<dl> 
<dt>PDL::Philosophy</dt> 
<dd>Why did we write PDL? This document explains some of the history and motivation behind the Perl Data Language. It is an attempt to answer the question &quot;Why PDL?&quot;.</dd> 
<dt>PDL::QuickStart</dt> 
<dd>Quick introduction to PDL features. A hands-on guide suitable for complete beginners. This page assumes no previous knowledge of Perl or PDL.</dd> 
<dt>PDL::Indexing</dt> 
<dd>After you have read the QuickStart guide, you should follow up with this document. This guide goes more deeply into the concepts of &quot;indexing&quot; and &quot;slicing&quot; and how they form the core of numerical analysis with PDL.</dd>
</dl> <h2>INTERMEDIATE</h2>
<dl> 
<dt>PDL::Broadcasting</dt> 
<dd><b>Broadcasting</b> is one of PDL's most powerful features. If you know MATLAB, you've heard of &quot;vectorizing&quot;. Well, <b>broadcasting</b> is like &quot;vectorizing on steroids&quot;. It lets you make very fast and compact code by avoiding nested loops. All vector-based languages do this, but PDL generalizes the technique to all sorts of applications. <p>This tutorial introduces PDL's broadcasting feature, and it shows an example implementing Conway's Game of Life in 10 lines and 80 times faster than a classical implementation.</p> </dd> 
<dt>PDL::BadValues</dt> 
<dd>Sometimes it is useful to specify that a certain value is &quot;bad&quot; or &quot;missing&quot;. Scientific instruments some times include portions of invalid data. For example, a CCD camera might produce an image with over-exposed pixels. PDL's &quot;bad values&quot; feature gives you an easy way to deal with this sort of imperfect data.</dd> 
<dt>PDL::Tips</dt> 
<dd>Tips and suggestions for using PDL. This page is an assorted collection of programming tidbits that some PDL users have found useful. Some of these tips might be of help when you write your programs.</dd>
</dl> <h2>ADVANCED</h2>
<dl> 
<dt>PDL::PP</dt> 
<dd>PDL's Pre-Processor is one of PDL's most powerful features. You write a function definition in special markup and the preprocessor generates real C code which can be compiled. With PDL:PP you get the full speed of native C code without having to deal with the full complexity of the C language.</dd> 
<dt>PDL::API</dt> 
<dd>A simple cookbook explaining how to create ndarray manually, either from Perl or from C/XS code. This page covers the PDL core routines that comprise the PDL API. If you need to access ndarrays from C/XS, this is the document for you.</dd> 
<dt>PDL::Internals</dt> 
<dd>Description of the inner workings of the PDL module. Very few people need to see this. This page is mainly for PDL developers, or people interested in debugging PDL or changing the internals of PDL. If you can read this document and understand all of it, and you additionally understand PDL::PP, you will be awarded the title of &quot;PDL Guru&quot;.</dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright 2010 Daniel Carrera (dcarrera@gmail.com). You can distribute and/or modify this document under the same terms as the current Perl license.</p>
<p>See: http://dev.perl.org/licenses/</p>
