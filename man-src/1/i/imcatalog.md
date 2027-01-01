---
title: "imcatalog(1)"
name: "imcatalog"
section: "1"
letter: "i"
url: "/docs/linux/man/1-imcatalog/"
description: "imcat – List catalog stars in FITS and IRAF image files"
---

<p>imcat - List catalog stars in FITS and IRAF image files</p> <h2>Synopsis</h2>
<pre><code>imcat [options] FITS or IRAF file(s)</code></pre><h2>Description</h2>
<p>Search given catalog within area described by the world coordinate system in an image header. May be called as imuac to search the USNO A 1.0 catalog, imusac to search the USNO SA 1.0 catalog, or imgsc to search the HST Guide Star Catalog.</p> <h2>Options</h2>
<dl> 
<dt><b>-b [&lt;RA&gt; &lt;Dec&gt;]</b></dt> 
<dd>Output in B1950, optional new image center in B1950 (FK4) RA and Dec to replace that in image header</dd> 
<dt><b>-c &lt;name&gt;</b></dt> 
<dd>Reference catalog (gsc(=HST GSC), ua2(=USNO-A2.0), TMC(=2MASS Point Source Catalog), gsc2(=GSC II), ub1(=USNO-B1.0), local file, etc.)</dd> 
<dt><b>-d</b></dt> 
<dd>Output RA,Dec positions in fractional degrees</dd> 
<dt><b>-e</b></dt> 
<dd>Output in ecliptic longitude and latitude</dd> 
<dt><b>-g</b></dt> 
<dd>Output in galactic longitude and latitude</dd> 
<dt><b>-h</b></dt> 
<dd>Print heading, else do not</dd> 
<dt><b>-i</b></dt> 
<dd>Print name instead of number in region file</dd> 
<dt><b>-j [&lt;RA&gt; &lt;Dec&gt;]</b></dt> 
<dd>Output in J2000, optional new image center in J2000 (FK5) RA and Dec to replace that in image header</dd> 
<dt><b>-k &lt;keyword&gt;</b></dt> 
<dd>Add this keyword to output from tab table search</dd> 
<dt><b>-m [&lt;bright magnitude&gt;] &lt;faint magnitude&gt;</b></dt> 
<dd>Limiting catalog magnitude(s) (default none, bright -2 if only faint is given)</dd> 
<dt><b>-n &lt;num&gt;</b></dt> 
<dd>Number of brightest stars to print</dd> 
<dt><b>-o &lt;type&gt;</b></dt> 
<dd>Set HST Guide Star object class to print (0=stars, 3=nonstars, -1=all, -2=band)</dd> 
<dt><b>-p &lt;scale&gt;</b></dt> 
<dd>Initial plate scale in arcsec per pixel (default from file)</dd> 
<dt><b>-q &lt;c|d|o|s|x|v|+&gt;</b></dt> 
<dd>Write SAOimage region file with this shape, o=circle, s=square, d=diamond, +=cross, and x=X, with the radius scaled with magnitude unless specified with a -r command line entry. v will cause stellar Guide Stars to plot with a + and nonstellar Guide Stars to plot with an x. If character is is preceded by p, the size specified by the -r command is assumed to be in pixels, not arcseconds. A p alone specifies a circle in pixels.</dd> 
<dt><b>-r &lt;radius&gt;</b></dt> 
<dd>Write SAOimage region file with shapes (default CIRCLE) of this radius in arcseconds. SAOimage can then read this file, with will have positions and radii in pixels and plot it over an image. If the radius is specified as zero, the output radii will scale between 5 and dim/100 over the range of magnitudes of sources found in the image area. If the -q option is specified with a 'p' in it, this number is assumed to be in pixels instead of arcseconds.</dd> 
<dt><b>-s d|m|n|p|r|x|y</b></dt> 
<dd>Sort by (d)eclination, (m)agnitude, (n)o sort, (p)distance from center, (r)ight ascension, image (x) or (y).</dd> 
<dt><b>-t</b></dt> 
<dd>Tab table to standard output as well as file</dd> 
<dt><b>-u num</b></dt> 
<dd>USNO catalog single plate number to accept</dd> 
<dt><b>-v</b></dt> 
<dd>Verbose listing of processing intermediate results</dd> 
<dt><b>-w</b></dt> 
<dd>Write tab table output file imagename.cat</dd> 
<dt><b>-x x y</b></dt> 
<dd>X and Y coordinates of reference pixel (default is CRPIXn or center of image)</dd> 
<dt><b>-y epoch</b></dt> 
<dd>Epoch of image for proper motions</dd> 
<dt><b>-z</b></dt> 
<dd>Use AIPS classic projections instead of WCSLIB; use CD matrix or CDELT instead of polynomial solution.</dd>
</dl> <h2>See Also</h2>
<p>scat()</p>
 <h2>Web Page</h2>
<p>http://tdc-www.harvard.edu/software/wcstools/imcat/</p>
 <h2>Author</h2>
<p>Jessica Mink, SAO (jmink@cfa.harvard.edu)</p>
