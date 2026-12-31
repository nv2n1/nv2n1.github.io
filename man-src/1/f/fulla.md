---

title: "fulla(1)"
name: "fulla"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fulla/"
description: "fulla – Correct lens distortion, vignetting and chromatic aberration"
---

<p>fulla – Correct lens distortion, vignetting and chromatic aberration</p> <h2>SYNOPSIS</h2>
<pre><code>fulla [options] inputfile(s)</code></pre><h2>DESCRIPTION</h2>
<p>Apply radial or flat-field vignetting correction as well as geometrical radial distortion and transversal chromatic aberration correction.</p>
<p>fulla can be used to batch correct a large number of files. Radial distortion coefficients can be read from a lens database.</p>
<p>Vignetting correction is done the same way as described in the nona script file documentation, or from lens database. Vignetting correction can be done based on a flat-field or a radial scaling.</p>
<p>Vignetting correction by flat-field division: <br/> I = I / c, c = flat-field / mean(flat-field)</p>
<p>Radial vignetting correction: <br/> I = I / c, c = a + b*r^2 + c*r^4 + d*r^6</p>
<p>The radial distortion correction is identical to the one implemented by PanoTools:</p>
<p>r_new = a*r^4 + b*r^3 + c*r^2 + d*r [1]</p>
<p>Since transversal chromatic aberrations (TCA) leads to differently scaled objects in the red, green and blue channel, it can be corrected by scaling the red and blue channel so that they match the green channel. Most applications, like Photoshop or Picture Window Pro offer TCA correction by linear scaling. This is equal to varying the d parameter in equation [1].</p>
<p>See http://hugin.sf.net/tutorials/tca for a method to determine these parameters.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--green=db|a:b:c:d</b></dt> 
<dd>Correct radial distortion coefficient for all channels, (a, b, c, d) Specify 'db' for database lookup or the 4 coefficients a:b:c:d</dd> 
<dt><b>--blue=db|a:b:c:d</b></dt> 
<dd>Correct radial distortion coefficients for blue channel, (a, b, c, d). This is applied on top of the <b>--green</b> distortion coefficients, use for TCA corr Specify 'db' for database lookup or the 4 coefficients a:b:c:d</dd> 
<dt><b>--red=db|a:b:c:d</b></dt> 
<dd>Correct radial distortion coefficients for red channel, (a, b, c, d). This is applied on top of the <b>--green</b> distortion coefficients, use for TCA corr Specify 'db' for database lookup or the 4 coefficients a:b:c:d</dd> 
<dt><b>--camera-maker=Maker</b></dt> 
<dd>Camera manufacturer, for database query</dd> 
<dt><b>--camera-model=Cam</b></dt> 
<dd>Camera name, for database query</dd> 
<dt><b>--lensname=Lens</b></dt> 
<dd>Lens name, for database query</dd>
</dl> 
<p>Specify --camera-maker and --camera-model for fixed lens cameras or --lensname for interchangeable lenses.</p> 
<dl> 
<dt><b>--focallength=50</b></dt> 
<dd>Specify focal length in mm, for database query</dd> 
<dt><b>--aperature=3.5</b></dt> 
<dd>Specify aperture for vignetting data database query</dd> 
<dt><b>--dont-rescale</b></dt> 
<dd>Do not rescale the image to avoid black borders.</dd> 
<dt><b>--flatfield=filename</b></dt> 
<dd>Vignetting correction by flatfield division I = I / c, c = flatfield / mean(flatfield)</dd> 
<dt><b>--vignetting=db|a:b:c:d</b></dt> 
<dd>Correct vignetting (by division) Specify db for database look up or the the 4 coefficients a:b:c:d I = I / ( a + b*r^2 + c*r^4 + d*r^6)</dd> 
<dt><b>--linear</b></dt> 
<dd>Do vignetting correction in linear color space</dd> 
<dt><b>--gamma=value</b></dt> 
<dd>Gamma of input data. Used for gamma correction before and after flatfield correction</dd> 
<dt><b>threads=n</b></dt> 
<dd>Number of threads that should be used</dd> 
<dt><b>-h|--help</b></dt> 
<dd>Display help</dd> 
<dt><b>--output=name</b></dt> 
<dd>Set output filename. If more than one image is given, the name will be used as suffix. (default suffix: _corr)</dd> 
<dt><b>--compression=value</b></dt> 
<dd>Compression of the output files. For jpeg output: 0-100 For tiff output: PACKBITS, DEFLATE, LZW</dd> 
<dt><b>--offset=X:Y</b></dt> 
<dd>Horizontal and vertical shift</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose</dd>
</dl> <h2>AUTHORS</h2>
<p>Written by Pablo d'Angelo. Also contains contributions from Douglas Wilkins, Ippei Ukai, Ed Halley, Bruno Postle, Gerry Patterson, Brent Townshend and Thomas Modes.</p>
