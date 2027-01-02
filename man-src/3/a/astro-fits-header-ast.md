---
title: "Astro::FITS::Header::AST(3)"
name: "astro-fits-header-ast"
section: "3"
letter: "a"
url: "/docs/linux/man/3-astro-fits-header-ast/"
description: "Astro::FITS::Header::AST – Manipulates FITS headers from an AST object"
---

<p>Astro::FITS::Header::AST – Manipulates FITS headers from an AST object</p> <h2>SYNOPSIS</h2>
<pre><code>  use Astro::FITS::Header::AST;
  $header = new Astro::FITS::Header::AST( FrameSet =&gt; $wcsinfo );
  $header = new Astro::FITS::Header::AST( FrameSet =&gt; $wcsinfo,
                                          Encoding =&gt; 'FITS-IRAF' );
  $header = new Astro::FITS::Header::AST( Cards =&gt; \@cards );</code></pre><h2>DESCRIPTION</h2>
<p>This module makes use of the Starlink::AST module to read the FITS HDU from an AST FrameSet object.</p>
<p>It stores information about a FITS header block in an object. Takes an hash as an argument, with an array reference pointing to an Starlink::AST FramSet object.</p> <h2>REVISION</h2>
<p>$Id$</p> <h2>METHODS</h2>
<dl> 
<dt><b>configure</b></dt> 
<dd>Reads a FITS header from a Starlink::AST FrameSet object  <pre>  $header-&gt;configure( FrameSet =&gt; $wcsinfo );
    </pre> <p>Base class initialisation also works:</p>  <pre>  $header-&gt;configure( Cards =&gt; \@cards );
    </pre> <p>Accepts a reference to an Starlink::AST FrameSet object.</p> <p>If a specific encoding is required, this can be specified using the Encoding argument. Default is FITS-WCS if no Encoding is given. Note that not all framesets can be encoded using FITS-WCS.</p>  <pre>  $header-&gt;configure( FrameSet =&gt; $wcsinfo, Encoding =&gt; &quot;Native&quot; );
    </pre> <p>If Encoding is specified but undefined, the default will be decided by AST.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>&quot;Starlink::AST&quot;, &quot;Astro::FITS::Header&quot;</p> <h2>AUTHORS</h2>
<p>Alasdair Allan &lt;aa@astro.ex.ac.uk&gt;, Tim Jenness &lt;t.jenness@jach.hawaii.edu&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2007-2011 Science and Technology Facilities Council. Copyright (C) 2001-2005 Particle Physics and Astronomy Research Council. All Rights Reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful,but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 59 Temple Place,Suite 330, Boston, MA 02111-1307, USA</p>
