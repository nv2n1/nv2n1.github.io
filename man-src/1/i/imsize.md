---

title: "imsize(1)"
name: "imsize"
section: "1"
letter: "i"
url: "/docs/linux/man/1-imsize/"
description: "imsize – Print size of image in WCS and pixels"
---

<p>imsize - Print size of image in WCS and pixels</p> <h2>Synopsis</h2>
<pre><code>imsize [-vcd] [-p scale] [-b ra dec] [-j ra dec] FITS or IRAF file(s)</code></pre><h2>Description</h2>
<p><i>imsize</i> is a utility for printing the region covered by an image using the world coordinate system parameters in IRAF and FITS image headers. It converts IRAF .imh image headers to a FITS format before extracting the information. For IRAF files, the image dimensions and the object name are set from the binary portion of the header.</p> <h2>Options</h2>
<dl> 
<dt><b>-b [&lt;RA&gt; &lt;Dec&gt;]</b></dt> 
<dd>Output B1950 (B1950) coordinates (optional center)</dd> 
<dt><b>-c</b></dt> 
<dd>Format output without pixel dimensions (optional size change)</dd> 
<dt><b>-d</b></dt> 
<dd>Format output as input to DSS getimage (optional size change)</dd> 
<dt><b>-e</b></dt> 
<dd>Add epoch of image to output line</dd> 
<dt><b>-j [&lt;RA&gt; &lt;Dec&gt;]</b></dt> 
<dd>Output J2000 (J2000) coordinates (optional center)</dd> 
<dt><b>-n &lt;number&gt;</b></dt> 
<dd>Number of decimal places in output (default 3)</dd> 
<dt><b>-p &lt;scale&gt;</b></dt> 
<dd>Initial plate scale in arcsec per pixel (default 0)</dd> 
<dt><b>-r</b></dt> 
<dd>Print range in RA and Dec</dd> 
<dt><b>-v</b></dt> 
<dd>Print more intermediate information for debugging</dd> 
<dt><b>-z</b></dt> 
<dd>Use AIPS classic projections instead of WCSLIB  </dd>
</dl> <h2>Author</h2>
<p>Jessica Mink, SAO (jmink@cfa.harvard.edu)</p>
