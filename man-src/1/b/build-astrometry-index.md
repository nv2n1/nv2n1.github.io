---
title: "build-astrometry-index(1)"
name: "build-astrometry-index"
section: "1"
letter: "b"
url: "/docs/linux/man/1-build-astrometry-index/"
description: "build-astrometry-index – Create astrometry.net index files"
---

<p>build-astrometry-index – Create astrometry.net index files</p> <h2>SYNOPSIS</h2>
<pre><code>build-astrometry-index [options] -i catalog -o file -P scale</code></pre><h2>DESCRIPTION</h2>
<p><b>build-astrometry-index</b> takes a FITS catalog table containing at least <i>RA</i><b>, </b><i>DEC</i>, and <i>magnitude</i> columns and converts it into an index file that can be used by the astrometry.net programs like <b>solve-index</b> (1).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-i</b> <i>catalog</i></dt> 
<dd>Input FITS catalog: source RA,DEC, etc.</dd> 
<dt><b>-e</b> <i>extension</i></dt> 
<dd>FITS extension to read when <b>-i</b> is specified.</dd> 
<dt><b>-1</b> <i>index</i></dt> 
<dd>Share another index's stars (alternatively to <b>-i</b>/<b>-e</b>).</dd> 
<dt><b>-o</b> <i>file</i></dt> 
<dd>Output filename for index</dd> 
<dt><b>-N</b> <i>nside</i></dt> 
<dd>Healpix Nside for quad-building</dd> 
<dt><b>-l</b> <i>size</i></dt> 
<dd>Minimum quad size (arcminutes)</dd> 
<dt><b>-u</b> <i>size</i></dt> 
<dd>Maximum quad size (arcminutes)</dd> 
<dt><b>-P</b> <i>number</i></dt> 
<dd>Use 'preset' values for <b>-N</b>, <b>-l</b>, and <b>-u</b>. The scale-number is the last two digits of the pre-cooked index filename -- eg., index-205 is <b>-P</b> <i>5</i>.</dd>
<dd><b>-P</b> <i>0</i> should be good for images about 6 arcmin in size and it goes in steps of sqrt(2), so:</dd> 
 
<dd><b>-P</b> <i>2</i> should work for images about 12 arcmin across</dd> 
 
<dd><b>-P</b> <i>4</i> should work for images about 24 arcmin across</dd> 
 
<dd><b>-P</b> <i>6</i> should work for images about 1 degree across</dd> 
 
<dd><b>-P</b> <i>8</i> should work for images about 2 degree across</dd> 
 
<dd><b>-P</b> <i>10</i> should work for images about 4 degree across etc... up to <b>-P</b> <i>19</i></dd></dl>
<dl> 
<dt><b>-S</b> <i>column</i></dt> 
<dd>Sort column (default: assume the input file is already sorted)</dd> 
<dt><b>-f</b></dt> 
<dd>Sort in descending order (eg, for FLUX); default ascending (eg, for MAG)</dd> 
<dt><b>-A</b> <i>column</i></dt> 
<dd>Specify the RA column name in the input FITS table (default &quot;RA&quot;)</dd> 
<dt><b>-D</b> <i>column</i></dt> 
<dd>Specify the Dec column name in the input FITS table (default &quot;Dec&quot;)</dd> 
<dt><b>-B</b> <i>val</i></dt> 
<dd>Cut any object whose sort-column value is less than <i>val</i>; for mags this is a bright limit</dd> 
<dt><b>-U</b></dt> 
<dd>Healpix Nside for uniformization (default: same as <b>-n</b>)</dd> 
<dt><b>-H</b> <i>big healpix</i></dt> 
<dd>Big healpix; default is all-sky</dd> 
<dt><b>-s</b> <i>Nside</i></dt> 
<dd>Big healpix Nside; default is 1</dd> 
<dt><b>-m</b> <i>margin</i></dt> 
<dd>Add a margin of <i>margin</i> healpixels; default 0</dd> 
<dt><b>-n</b> <i>sweeps</i></dt> 
<dd>Sweeps (ie, number of stars per fine healpix grid cell); default 10</dd> 
<dt><b>-r</b> <i>radius</i></dt> 
<dd>Deduplication radius in arcseconds; default no deduplication</dd> 
<dt><b>-j</b> <i>jitter</i></dt> 
<dd>Positional error of stars in the reference catalog (in arcsec; default 1)</dd> 
<dt><b>-d</b> <i>dimquads</i></dt> 
<dd>Number of stars in a &quot;quad&quot; (default 4).</dd> 
<dt><b>-p</b> <i>passes</i></dt> 
<dd>Number of rounds of quad-building (ie, number of quads per healpix cell, default 16)</dd> 
<dt><b>-R</b> <i>reuse</i></dt> 
<dd>Number of times a star can be used (default: 8)</dd> 
<dt><b>-L</b> <i>max-reuses</i></dt> 
<dd>Make extra passes through the healpixes, increasing the <b>-r</b> reuse limit each time, up to <i>max-reuses</i>.</dd> 
<dt><b>-E</b></dt> 
<dd>Scan through the catalog, checking which healpixes are occupied.</dd> 
<dt><b>-I</b> <i>id</i></dt> 
<dd>Set the unique ID of this index</dd> 
<dt><b>-M</b></dt> 
<dd>In-memory (don't use temp files)</dd> 
<dt><b>-T</b></dt> 
<dd>Don't delete temp files</dd> 
<dt><b>-t</b> <i>dir</i></dt> 
<dd>Use this temp directory (default: /tmp)</dd> 
<dt><b>-v</b></dt> 
<dd>Add verbosity.</dd>
</dl> <h2>AUTHOR</h2>
<p>The Astrometry.net team. Principal investigators are David W. Hogg (NYU) and Dustin Lang (CMU).</p> <h2>SEE ALSO</h2>
<p>hpsplit (1), solve-field (1) <br/> For a tutorial, see http://astrometry.net/doc/build-index.html</p>
