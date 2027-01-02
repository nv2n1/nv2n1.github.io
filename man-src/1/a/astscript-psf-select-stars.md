---
title: "astscript-psf-select-stars(1)"
name: "astscript-psf-select-stars"
section: "1"
letter: "a"
url: "/docs/linux/man/1-astscript-psf-select-stars/"
description: "astscript-psf-select-stars – Select good stars for constructing the PSF"
---

<p>astscript-psf-select-stars – Select good stars for constructing the PSF</p> <h2>SYNOPSIS</h2>
<pre><code>astscript-psf-select-stars [OPTIONS] image.fits</code></pre><h2>DESCRIPTION</h2>
<p>Build a catalogue of &quot;good stars&quot; that will be considered for constructing an extended and non parametric PSF. Here, &quot;good stars&quot; means that they don't have close objects that affect it sourrondings and consequently they are not contaminated. The script will construct a catalog of stars from reference datasets (Gaia) if the user does not provide another one. In addition to this, other parameters like the axis ratio are considered to filter the sample and select only proper stars.</p> <h3>astscript-psf-select-stars options:</h3>
<dl> 
 
<dd>Input:</dd>
</dl>
<dl> 
<dt><b>-h</b>, <b>--hdu</b>=<i>STR</i>/INT</dt> 
<dd>HDU/Extension name of number of the input file.</dd> 
<dt><b>-S</b>, <b>--segmented</b>=<i>STR</i></dt> 
<dd>Segmentation file obtained by Segment (astsegment).</dd> 
<dt><b>-D</b>, <b>--dataset</b>=<i>STR</i></dt> 
<dd>Query dataset (&quot;gaia <b>--dataset</b>=<i>edr3</i>&quot;, etc.).</dd> 
<dt><b>-r</b>, <b>--racolumn</b>=<i>STR</i></dt> 
<dd>Right Ascension (R.A.) column name.</dd> 
<dt><b>-d</b>, <b>--deccolumn</b>=<i>STR</i></dt> 
<dd>Declination (Dec) column name.</dd> 
<dt><b>-f</b>, <b>--field</b>=<i>STR</i></dt> 
<dd>Magnitude column name (&quot;phot_rp_mean_mag&quot;, for Gaia).</dd>
</dl>
<p><b>-p</b>, <b>--parallaxanderrorcolumn</b>=<i>STR</i>,STR The name of the parallax column.</p>
<p><b>-m</b>, <b>--magnituderange</b>=<i>FLT</i>,FLT The range of magnitude.</p>
<dl> 
<dt><b>-Q</b>, <b>--minaxisratio</b>=<i>FLT</i></dt> 
<dd>Minimum axis ratio to be accepted (default to 0.9).</dd> 
<dt><b>-M</b>, <b>--mindistdeg</b>=<i>FLT</i></dt> 
<dd>Minimum distance to more bright neighbor stars. to be accepted, in degrees.</dd> 
<dt><b>-c</b>, <b>--catalog</b>=<i>STR</i></dt> 
<dd>Catalog of stars containing: ra, dec, magnitude, parrallax, parrallax_error.</dd> 
<dt><b>-a</b>, <b>--matchaperturedeg</b>=<i>FLT</i> Aperture, in pixels, to match catalogue ra and</dt> 
<dd>dec coordinates with clumps' ra and dec.</dd> 
<dt><b>-F</b>, <b>--faintmagdiff</b></dt> 
<dd>The difference from the faintest star which the user will be determined the faintest star in '--magnituderange' option.</dd> 
<dt><b>-b</b>, <b>--brightmag</b></dt> 
<dd>The limit for selecting wider range of bright stars.</dd>
<dd>Output:</dd></dl>
<dl> 
<dt><b>-o</b>, <b>--output</b></dt> 
<dd>Output table with the object coordinates.</dd> 
<dt><b>-t</b>, <b>--tmpdir</b></dt> 
<dd>Directory to keep temporary files.</dd> 
<dt><b>-k</b>, <b>--keeptmp</b></dt> 
<dd>Keep temporal/auxiliar files.</dd>
<dd>Operating mode:</dd></dl>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print this help.</dd> 
<dt><b>--cite</b></dt> 
<dd>BibTeX citation for this program.</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Don't print any extra information in stdout.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print program version.</dd>
</dl>
<p>Mandatory or optional arguments to long options are also mandatory or optional for any corresponfing short options.</p>
<p>GNU Astronomy Utilities home page: http://www.gnu.org/software/gnuastro/</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to bug-gnuastro@gnu.org</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2020-2025 Free Software Foundation, Inc. License GPLv3+: GNU General public license version 3 or later. <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
<p>Written/developed by Sepideh Eskandarlou.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>astscript-psf-select-stars</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>astscript-psf-select-stars</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info astscript-psf-select-stars</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
