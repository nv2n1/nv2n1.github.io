---
title: "Astro::FITS::Header::CFITSIO(3)"
name: "astro-fits-header-cfitsio"
section: "3"
letter: "a"
url: "/docs/linux/man/3-astro-fits-header-cfitsio/"
description: "Astro::FITS::Header::CFITSIO – Manipulates FITS headers from a FITS file"
---

<p>Astro::FITS::Header::CFITSIO – Manipulates FITS headers from a FITS file</p> <h2>SYNOPSIS</h2>
<pre><code>  use Astro::FITS::Header::CFITSIO;
  $header = new Astro::FITS::Header::CFITSIO( Cards =&gt; \@array );
  $header = new Astro::FITS::Header::CFITSIO( File =&gt; $file );
  $header = new Astro::FITS::Header::CFITSIO( fitsID =&gt; $ifits );
  $header-&gt;writehdr( File =&gt; $file );
  $header-&gt;writehdr( fitsID =&gt; $ifits );</code></pre><h2>DESCRIPTION</h2>
<p>This module makes use of the CFITSIO module to read and write directly to a FITS HDU.</p>
<p>It stores information about a FITS header block in an object. Takes an hash as an argument, with either an array reference pointing to an array of FITS header cards, or a filename, or (alternatively) and FITS identifier.</p> <h2>REVISION</h2>
<p>$Id$</p> <h2>METHODS</h2>
<dl> 
<dt><b>configure</b></dt> 
<dd>Reads a FITS header from a FITS HDU  <pre>  $header-&gt;configure( Cards =&gt; \@cards );
  $header-&gt;configure( fitsID =&gt; $ifits );
  $header-&gt;configure( File =&gt; $file );
  $header-&gt;configure( File =&gt; $file, ReadOnly =&gt; $bool );
    </pre> <p>Accepts an FITS identifier or a filename. If both fitsID and File keys exist, fitsID key takes priority.</p> <p>If &quot;File&quot; is specified, the file is normally opened in ReadWrite mode. The &quot;ReadOnly&quot; argument takes a boolean value which determines whether the file is opened ReadOnly.</p> </dd> 
<dt><b>writehdr</b></dt> 
<dd>Write a FITS header to a FITS file  <pre>  $header-&gt;writehdr( File =&gt; $file );
  $header-&gt;writehdr( fitsID =&gt; $ifits );
    </pre> <p>Its accepts a FITS identifier or a filename. If both fitsID and File keys exist, fitsID key takes priority.</p> <p>Throws an exception (croaks) on error.</p> </dd>
</dl> <h2>NOTES</h2>
<p>This module requires Pete Ratzlaff's Astro::FITS::CFITSIO module, and William Pence's &quot;cfitsio&quot; subroutine library (v2.1 or greater).</p> <h2>SEE ALSO</h2>
<p>Astro::FITS::Header, Astro::FITS::Header::Item, Astro::FITS::Header::NDF, Astro::FITS::CFITSIO</p> <h2>AUTHORS</h2>
<p>Alasdair Allan &lt;aa@astro.ex.ac.uk&gt;, Jim Lewis &lt;jrl@ast.cam.ac.uk&gt;, Diab Jerius.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2007-2009 Science &amp; Technology Facilities Council. Copyright (C) 2001-2006 Particle Physics and Astronomy Research Council. All Rights Reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful,but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 59 Temple Place,Suite 330, Boston, MA 02111-1307, USA</p>
