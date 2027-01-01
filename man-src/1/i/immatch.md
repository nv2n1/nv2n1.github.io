---
title: "immatch(1)"
name: "immatch"
section: "1"
letter: "i"
url: "/docs/linux/man/1-immatch/"
description: "immatch – AME"
---

<p>immatch – AME</p> <h2>SYNOPSIS</h2>
<pre><code>[-vl] [-m mag] [-n frac] [-s mode] [-g class] [-h maxref] [-i peak]</code></pre><h2>DESCRIPTION</h2>
<p>Match catalog to image stars from WCS in image file</p>
<dl> 
 
<dd>[-c catalog] [-p scale] [-b ra dec] [-j ra dec] [-r deg] [-t tol] [-x x y] [-y frac] FITS or IRAF file(s)</dd>
</dl>
<p><b>-a</b> ang: initial rotation angle in degrees (default 0)</p>
<p><b>-b</b>: initial center in B1950 (FK4) RA and Dec</p>
<p><b>-c</b> cat: reference catalog (gsc, uac, ujc, tab table file</p>
<p><b>-d</b> cat: Use following DAOFIND output catalog instead of search</p>
<p><b>-f</b>: Write output X Y RA Dec, instead of N RA Dec X Y</p>
<p><b>-g</b> num: Guide Star Catalog class (<b>-1</b>=<i>all</i>,0,3 (default <b>-1</b>)</p>
<p><b>-h</b> num: maximum number of reference stars to use (10-200, default 25</p>
<p><b>-i</b> num: minimum peak value for star in image (&lt;0=-sigma)</p>
<p><b>-j</b>: initial center in J2000 (FK5) RA and Dec</p>
<p><b>-k</b>: magnitude to use (1 to nmag)</p>
<p><b>-l</b>: reflect left&lt;-&gt;right before rotating and fitting</p>
<p><b>-mx</b> m1[,m2]: initial reference catalog magnitude and limits</p>
<p><b>-p</b> num: initial plate scale in arcsec per pixel (default 0)</p>
<p><b>-q</b>: fit image to catalog magnitude polynomial(s)</p>
<p><b>-r</b> ang: rotation angle in degrees before fitting (default 0)</p>
<p><b>-s</b> frac: use this fraction extra stars (default 1.0)</p>
<p><b>-t</b> tol: offset tolerance in pixels (default 20)</p>
<p><b>-u</b> num: USNO catalog single plate number to accept</p>
<p><b>-v</b>: verbose</p>
<p><b>-w</b>: rotate image WCS with image</p>
<p><b>-x</b> x y: X and Y coordinates of reference pixel (default is center)</p>
<p><b>-y</b> num: multiply image dimensions by this for search (default is 1)</p>
<p><b>-z</b>: use AIPS classic projections instead of WCSLIB</p>
