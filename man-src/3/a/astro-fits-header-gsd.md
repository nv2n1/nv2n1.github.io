---
title: "Astro::FITS::Header::GSD(3)"
name: "astro-fits-header-gsd"
section: "3"
letter: "a"
url: "/docs/linux/man/3-astro-fits-header-gsd/"
description: "Astro::FITS::Header::GSD – Manipulate FITS headers from GSD files"
---

<p>Astro::FITS::Header::GSD – Manipulate FITS headers from GSD files</p> <h2>SYNOPSIS</h2>
<pre><code>  use Astro::FITS::Header::GSD;
  $hdr = new Astro::FITS::Header::GSD( Cards =&gt; \@cards );
  $hdr = new Astro::FITS::Header::GSD( gsdobj =&gt; $gsd );
  $hdr = new Astro::FITS::Header::GSD( File =&gt; $file );</code></pre><h2>DESCRIPTION</h2>
<p>This module makes use of the Starlink GSD module to read from a GSD header.</p>
<p>It stores information about a FITS header block in an object. Takes an hash as an argument, with either an array reference pointing to an array of FITS header cards, or a filename, or (alternatively) a GSD object.</p> <h2>METHODS</h2>
<dl> 
<dt><b>configure</b></dt> 
<dd>Reads a header from a GSD file.  <pre>  $hdr-&gt;configure( Cards =&gt; \@cards );
  $hdr-&gt;configure( Items =&gt; \@items );
  $hdr-&gt;configure( gsdobj =&gt; $gsd );
  $hdr-&gt;configure( File =&gt; $filename );
    </pre> <p>Accepts a GSD object or a filename. If both &quot;gsdobj&quot; and &quot;File&quot; keys exist, &quot;gsdobj&quot; key takes priority.</p> </dd> 
<dt><b>writehdr</b></dt> 
<dd>The GSD library is read-only. The writehdr method is not implemented for this sub-class.</dd>
</dl> <h2>NOTES</h2>
<p>This module requires the Starlink GSD module.</p>
<p>GSD supports keys that are longer than the 8 characters allowed as part of the FITS standard. GSD keys are truncated to 8 characters by this module.</p> <h2>SEE ALSO</h2>
<p>NDF, Astro::FITS::Header, Astro::FITS::Header::Item Astro::FITS::Header::CFITSIO, Astro::FITS::Header::NDF</p> <h2>AUTHORS</h2>
<p>Tim Jenness &lt;t.jenness@jach.hawaii.edu&gt;, Alasdair Allan &lt;aa@astro.ex.ac.uk&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2008-2011 Science &amp; Technology Facilities Council. Copyright (C) 2001-2002 Particle Physics and Astronomy Research Council. All Rights Reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful,but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 59 Temple Place,Suite 330, Boston, MA 02111-1307, USA</p>
