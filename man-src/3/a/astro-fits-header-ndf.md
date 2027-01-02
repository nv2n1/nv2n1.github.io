---
title: "Astro::FITS::Header::NDF(3)"
name: "astro-fits-header-ndf"
section: "3"
letter: "a"
url: "/docs/linux/man/3-astro-fits-header-ndf/"
description: "Astro::FITS::Header::NDF – Manipulate FITS headers from NDF files"
---

<p>Astro::FITS::Header::NDF – Manipulate FITS headers from NDF files</p> <h2>SYNOPSIS</h2>
<pre><code>  use Astro::FITS::Header::NDF;
  $hdr = new Astro::FITS::Header::NDF( Cards =&gt; \@cards );
  $hdr = new Astro::FITS::Header::NDF( Items =&gt; \@items );
  $hdr = new Astro::FITS::Header::NDF( ndfID =&gt; $indf );
  $hdr = new Astro::FITS::Header::NDF( File =&gt; $file );
  $hdr-&gt;writehdr( $indf );
  $hdr-&gt;writehdr( File =&gt; $file );</code></pre><h2>DESCRIPTION</h2>
<p>This module makes use of the Starlink NDF module to read and write to an NDF FITS extension or to a &quot;.HEADER&quot; block in an HDS container file. If the file is found to be an HDS container containing multiple NDFs at the top level, either the .HEADER NDF or the first NDF containing a FITS header is deemed to be the primary header, and all other headers a subsidiary headers indexed by the name of the NDF in the container.</p>
<p>It stores information about a FITS header block in an object. Takes an hash as an argument, with either an array reference pointing to an array of FITS header cards, array of &quot;Astro::FITS::Header::Item&quot; objects, or a filename, or (alternatively) an NDF identifier.</p>
<p>Currently, subheader support is readonly.</p> <h2>METHODS</h2>
<dl> 
<dt><b>configure</b></dt> 
<dd>Reads a FITS header from an NDF.  <pre>  $hdr-&gt;configure( Cards =&gt; \@cards );
  $hdr-&gt;configure( ndfID =&gt; $indf );
  $hdr-&gt;configure( File =&gt; $filename );
    </pre> <p>Accepts an NDF identifier or a filename. If both &quot;ndfID&quot; and &quot;File&quot; keys exist, &quot;ndfID&quot; key takes priority.</p> <p>If the file is actually an HDS container, an attempt will be made to read a &quot;.HEADER&quot; NDF inside that container (this is the standard layout of UKIRT (and some JCMT) data files). If an extension is specified explicitly (that is not &quot;.sdf&quot;) that path is treated as an explicit path to an NDF. If an explicit path is specified no attempt is made to locate other NDFs in the HDS container.</p> <p>If the NDF can be opened successfully but there is no .MORE.FITS extension, an empty header is returned rather than throwing an error.</p> </dd> 
<dt><b>writehdr</b></dt> 
<dd>Write a FITS header to an NDF.  <pre>  $hdr-&gt;writehdr( ndfID =&gt; $indf );
  $hdr-&gt;writehdr( File =&gt; $file );
    </pre> <p>Accepts an NDF identifier or a filename. If both &quot;ndfID&quot; and &quot;File&quot; keys exist, &quot;ndfID&quot; key takes priority.</p> <p>Throws an exception (croaks) on error.</p> </dd>
</dl> <h2>NOTES</h2>
<p>This module requires the Starlink NDF module.</p> <h2>SEE ALSO</h2>
<p>NDF, Astro::FITS::Header, Astro::FITS::Header::Item Astro::FITS::Header::CFITSIO</p> <h2>AUTHORS</h2>
<p>Tim Jenness &lt;t.jenness@jach.hawaii.edu&gt;, Alasdair Allan &lt;aa@astro.ex.ac.uk&gt;, Brad Cavanagh &lt;b.cavanagh@jach.hawaii.edu&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2008-2009 Science &amp; Technology Facilities Council. Copyright (C) 2001-2005 Particle Physics and Astronomy Research Council. All Rights Reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful,but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 59 Temple Place,Suite 330, Boston, MA 02111-1307, USA</p>
