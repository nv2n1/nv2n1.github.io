---

title: "imgsc(1)"
name: "imgsc"
section: "1"
letter: "i"
url: "/docs/linux/man/1-imgsc/"
description: "imgsc – Find HST GSC stars in FITS or IRAF image files"
---

<p>imgsc - Find HST GSC stars in FITS or IRAF image files</p> <h2>Synopsis</h2>
<pre><code>imgsc [options] FITS or IRAF file(s)</code></pre><h2>Description</h2>
<p>Search the HST Guide Star Catalog within the area described by the world coordinate system in an image header. This is a link to imcat rather than a separate executable.</p> <h2>Options</h2>
<dl> 
<dt><b>-b [&lt;RA&gt; &lt;Dec&gt;]</b></dt> 
<dd>Output in B1950, optional new image center in B1950 (FK4) RA and Dec</dd> 
<dt><b>-c &lt;name&gt;</b></dt> 
<dd>Reference catalog (gsc, ujc, or tab table file</dd> 
<dt><b>-g &lt;class&gt;</b></dt> 
<dd>Guide Star Catalog class (-1=all,0,3 (default -1)</dd> 
<dt><b>-h</b></dt> 
<dd>Print heading, else do not</dd> 
<dt><b>-j [&lt;RA&gt; &lt;Dec&gt;]</b></dt> 
<dd>Output in J2000, optional new image center in J2000 (FK5) RA and Dec</dd> 
<dt><b>-m [&lt;bright magnitude&gt;] &lt;faint magnitude&gt;</b></dt> 
<dd>Limiting catalog magnitude(s) (default none, bright -2 if only faint is given)</dd> 
<dt><b>-n &lt;num&gt;</b></dt> 
<dd>Number of brightest stars to print</dd> 
<dt><b>-p &lt;scale&gt;</b></dt> 
<dd>Initial plate scale in arcsec per pixel (default 0)</dd> 
<dt><b>-s</b></dt> 
<dd>Sort by RA instead of flux</dd> 
<dt><b>-t</b></dt> 
<dd>Tab table to standard output as well as file</dd> 
<dt><b>-v</b></dt> 
<dd>Verbose listing of processing intermediate results</dd> 
<dt><b>-w</b></dt> 
<dd>Write tab table output file imagename.cat <b>-z</b> Use AIPS classic projections instead of WCSLIB; use CD matrix or CDELT instead of polynomial solution.</dd>
</dl> <h2>See Also</h2>
<p>imcat(),imuac(),imusac(),scat()</p> <h2>Author</h2>
<p>Jessica Mink, SAO (jmink@cfa.harvard.edu)</p>
