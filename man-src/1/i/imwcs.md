---

title: "imwcs(1)"
name: "imwcs"
section: "1"
letter: "i"
url: "/docs/linux/man/1-imwcs/"
description: "imwcs – Set WCS in FITS and IRAF image files"
---

<p>imwcs - Set WCS in FITS and IRAF image files</p> <h2>Synopsis</h2>
<pre><code>imwcs [options] FITS or IRAF filename</code></pre><h2>Description</h2>
<p><i>imwcs</i> (pronounced im-W-C-S) is a utility for setting the world coordinate system (WCS) of a FITS or IRAF image. The WCS is the relationship between sky coordinates and image pixels and can be described in a standard way in the header of an image. The program was originally written at the University of Iowa, but has been adapted and amplified by Jessica Mink at the Smithsonian Astrophysical Observatory.</p>
<p><i>imwcs</i> currently works only on images where the rotation about the center is known to within a few degrees It has been tested extensively only on images with near-zero rotation.</p>
<p>A plane-tangent projection (center right ascension and declination, plate scale, and rotation angle) is fit based on matches between stars in the image and stars in a reference catalog. The HST Guide Star Catalog, the USNO A 1.0, SA 1.0, or UJ Catalog, or a user-supplied, tab-delimited Starbase catalog may be used.</p>
 <h2>Options</h2>
<dl> 
<dt><b>-a &lt;angle&gt;</b></dt> 
<dd>Initial rotation angle in degrees (default 0)</dd> 
<dt><b>-b &lt;RA&gt; &lt;Dec&gt;</b></dt> 
<dd>Initial center in B1950 (FK4) RA and Dec (default=RA,DEC from file)</dd> 
<dt><b>-c &lt;catalog name&gt;</b></dt> 
<dd>Reference catalog (gsc(=HST GSC), ua2(=USNO-A2.0), TMC(=2MASS Point Source Catalog), gsc2(=GSC II), ub1(=USNO-B1.0), local file, etc.)</dd> 
<dt><b>-d &lt;catalog name&gt;</b></dt> 
<dd>Use this DAOFIND output catalog of X, Y, and magnitude instead of searching for stars in the image. The format is simply white-space-separated X, Y, and magnitue on a line, with # at the beginning of comment lines.</dd> 
<dt><b>-e</b></dt> 
<dd>Erase image WCS keywords, getting initial WCS from command line</dd> 
<dt><b>-f</b></dt> 
<dd>Write FITS output no matter what input</dd> 
<dt><b>-g &lt;class&gt;</b></dt> 
<dd>Guide Star Catalog class (-1=all,0,3) (default -1)</dd> 
<dt><b>-h &lt;number&gt;</b></dt> 
<dd>Change the maximum number of reference stars to match from 25 to</dd> 
<dt><b>-i &lt;counts&gt;</b></dt> 
<dd>Minimum peak value for star in image. If negative, use -&lt;counts&gt; standard deviations as minimum.</dd> 
<dt><b>-j &lt;RA&gt; &lt;Dec&gt;</b></dt> 
<dd>Initial center in J2000 (FK5) RA and Dec (default=RA,DEC from file)</dd> 
<dt><b>-k &lt;magnum&gt;</b></dt> 
<dd>Use this magnitude to sort brightest catalog stars.</dd> 
<dt><b>-l</b></dt> 
<dd>Reflect left&lt;-&gt;right before rotating and fitting</dd> 
<dt><b>-m [&lt;bright magnitude&gt;] &lt;faint magnitude&gt;</b></dt> 
<dd>Limiting catalog magnitude(s) (default none, bright -2 if only faint is given)</dd> 
<dt><b>-n &lt;number&gt;</b></dt> 
<dd>Number of parameters to fit (1-8, or digit string). The default is 2 (RA+Dec) if &lt;3 stars are matched, 3 (RA+Dec+scale) if &lt;5 stars are matched, or 4 (RA+Dec+scale+rot) if 5 or more stars are matched. Alternatively this may be a list of all of the parameters to fit, in the form nnnnnn.., where 1=RA, 2=Dec, 3=RA scale, 4=Dec scale, 5=rotation angle, 6=Y axis rotation (CD matrix), 7=RA reference pixel, and 8=Dec reference pixel.</dd> 
<dt><b>-o &lt;filename&gt;</b></dt> 
<dd>Write output to this file; may be the same as input file. This option automatically sets the <b>-w</b> option to write the file.</dd> 
<dt><b>-p &lt;scale&gt;</b></dt> 
<dd>Initial plate scale in arcsec per pixel (default 0)</dd> 
<dt><b>-q &lt;option list&gt;</b></dt> 
<dd>&lt;i&gt;terate, &lt;r&gt;ecenter, &lt;s&gt;igma clip, &lt;p&gt;olynomial, &lt;t&gt;olerance reduce (half for each iteration). A number following an option repeats the option that many times.</dd> 
<dt><b>-r &lt;angle&gt;</b></dt> 
<dd>Rotation angle in degrees before fitting (0, 90, 180, 270) (default 0)</dd> 
<dt><b>-s &lt;frac&gt;</b></dt> 
<dd>Use this fraction extra stars (default 1.0)</dd> 
<dt><b>-t &lt;num&gt;</b></dt> 
<dd>Offset tolerance in pixels (default 20)</dd> 
<dt><b>-u &lt;file&gt;</b></dt> 
<dd>File of X Y RA Dec assignments for initial WCS</dd> 
<dt><b>-v</b></dt> 
<dd>Verbose listing of processing intermediate results</dd> 
<dt><b>-w</b></dt> 
<dd>Write WCS to a new file (default is read-only) <b>-x</b> X and Y coordinates of reference pixel (default is image center) <b>-y</b> multiply image dimensions by this for search (default is 1) <b>-z</b> Use AIPS classic projections instead of WCSLIB; use CD matrix or CDELT instead of polynomial solution.  </dd>
</dl> <h2>Web Page</h2>
<p>http://tdc-www.harvard.edu/software/wcstools/imwcs/</p>
 <h2>Author</h2>
<p>Jessica Mink, SAO (jmink@cfa.harvard.edu)</p>
