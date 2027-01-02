---
title: "fit-wcs(1)"
name: "fit-wcs"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fit-wcs/"
description: "fit-wcs – Fit a transformation from x,y and matching RA,DEC coordinates"
---

<p>fit-wcs – Fit a transformation from x,y and matching RA,DEC coordinates</p> <h2>SYNOPSIS</h2>
<pre><code>fit-wcs [options] -x file -r file
fit-wcs [options] -c file</code></pre><h2>DESCRIPTION</h2>
<p>Given a list of x,y coordinates and matching RA,Dec coordinates, fit a transformation and produce a WCS file</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-x</b> <i>file</i></dt> 
<dd>XYls input file</dd> 
<dt><b>-X</b> <i>name</i></dt> 
<dd>X column name (default: FIELD_X)</dd> 
<dt><b>-Y</b> <i>name</i></dt> 
<dd>Y column name (default: FIELD_Y)</dd> 
<dt><b>-r</b> <i>file</i></dt> 
<dd>RDls input file</dd> 
<dt><b>-R</b> <i>name</i></dt> 
<dd>RA column name (default: INDEX_RA)</dd> 
<dt><b>-D</b> <i>name</i></dt> 
<dd>Dec column name (default: INDEX_DEC)</dd> 
<dt><b>-c</b> <i>file</i></dt> 
<dd>Correspondences file</dd> 
<dt><b>-o</b> <i>file</i></dt> 
<dd>WCS output file</dd> 
<dt><b>-s </b><i>sip</i><b></b></dt> 
<dd>SIP order (default is a WCS TAN solution, not SIP)</dd> 
<dt><b>-W </b><i>width</i><b></b></dt> 
<dd>Image width (default: max X position; used for SIP)</dd> 
<dt><b>-H </b><i>height</i><b></b></dt> 
<dd>Image height (default: max Y position; used for SIP)</dd> 
<dt><b>-C</b></dt> 
<dd>Set CRPIX to be the center of the field; SIP only</dd> 
<dt><b>-v</b></dt> 
<dd>Verbose</dd>
</dl> <h2>AUTHOR</h2>
<p>The Astrometry.net team. Principal investigators are David W. Hogg (NYU) and Dustin Lang (CMU).</p> <h2>SEE ALSO</h2>
<p>http://astrometry.net</p>
