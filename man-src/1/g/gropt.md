---
title: "gropt(1)"
name: "gropt"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gropt/"
description: "gropt – performing ray tracing computation of optical systems"
---

<p>gropt – performing ray tracing computation of optical systems</p> <h2>SYNOPSIS</h2>
<pre><code>gropt [options] &lt;input&gt; [...] [-o &lt;output&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>The purpose of the task `gropt` is to perform various computations in the framework of geometrical optics. The main input of the task is a descriptor file quantifying the various optical elements (lenses, mirrors, aperture stops, etc. and the respective materials) as well as the alignment geometry of these pieces. The output of `gropt` includes well-known products of optical analysis such as ray transfer matrices, analysis for multiple wavelengths, ray diagrams, 3D models for visualization, spot diagrams, models for spatially quantized point-spread functions, plate solutions and vignetting. The underlying ray trace library (see ./src/optcalc.[ch]) is also included in the program `firandom` in order to generate both precise and accurate simulated images that can be acquired with the given optical setup.</p> <h2>OPTIONS</h2> <h3>General options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Give general summary about the command line options.</dd> 
<dt><b>--long-help</b>, <b>--help-long</b></dt> 
<dd>Gives a detailed list of command line options.</dd> 
<dt><b>--wiki-help</b>, <b>--help-wiki</b>, <b>--mediawiki-help</b>, <b>--help-mediawiki</b></dt> 
<dd>Gives a detailed list of command line options in Mediawiki format.</dd> 
<dt><b>--version</b>, <b>--version-short</b>, <b>--short-version</b></dt> 
<dd>Give some version information about the program.</dd> 
<dt>&lt;input&gt;, <b>-i</b> &lt;input&gt;, <b>--input</b> &lt;input&gt;</dt> 
<dd>Name of the input file describing the optical system. Note that all of the length dimensions, including offsets, curvatures, curvature radii and higher order aspherical constants are needed to be defined in the units of millimeters. Reading from standard input can be forced using a single dash &quot;-&quot; as input file name.</dd>
</dl> <h3>Testing and benchmarking:</h3>
<dl> 
<dt><b>--speed-test</b> &lt;time/seconds&gt;</dt> 
<dd>In this mode, gropt runs a speed test to figure out the number of rays that can be traced during the given interval of time. Note that this speed depends on the optical system itself, so one should specify a valid input (see <b>-i</b>, <b>--input</b>).</dd>
</dl> <h3>Common options for the various analysis modes:</h3>
<dl> 
<dt><b>-l</b>, <b>--lambda</b>, <b>--wavelength</b> &lt;wavelength/microns&gt;</dt> 
<dd>The wavelength (in microns) of the ray set of the actual analysis.</dd> 
<dt><b>-f</b>, <b>--focus</b> &lt;focal-plane-position&gt;</dt> 
<dd>The position of the focal plane. It overrides the &quot;focal&quot; keyword in the input optical system description (see <b>-i</b>, <b>--input</b> for more).</dd> 
<dt><b>-x</b>, <b>--scale</b> &lt;pixel-scale&gt;</dt> 
<dd>The pixel scale (i.e. the pixel size), also in millimeters.</dd> 
<dt><b>-a</b>, <b>--angle</b> &lt;incident-angle/radians&gt;|&lt;normal_x&gt;,&lt;normal_y&gt;</dt> 
<dd>The incident angle of the incoming parallel rays. If a single parameter is given, then it is going to be interpreted as an angle in radians. If two parameters are given after <b>-a</b> or <b>--angle</b> then these are treated as the x and y components of the ray normal vector. By conventions, a single paramater of &quot;a&quot; is equivalent to &quot;0,sin(a)&quot;.</dd>
</dl> <h3>Spot diagram analysis:</h3>
<dl> 
<dt><b>-s</b>, <b>--spot-aperture</b> &lt;radius&gt;[,&lt;number-of-rings&gt;[,&lt;position&gt;]]</dt> 
<dd>The radius, the number of the rings and the offset of spot aperture. If omitted, the number of the rings is going to be one and the offset of the spot aperture is going to be zero. Note that the option <b>-o</b>, <b>--output</b> or <b>--output-spot</b> is needed to be specified in order to perform a spot diagram analysis.</dd> 
<dt><b>-o</b>, <b>--output</b>, <b>--output-spot</b> &lt;spot-diagram-output&gt;</dt> 
<dd>The name of the file to which the spot diagram output is intended to be written. To write the output to the standard output, use a dash (-) as a file name. To write the output to the file named as a dash, use <b>-o</b> ./- or something equivalent.</dd>
</dl> <h3>Ray transfer matrix analysis:</h3>
<dl> 
<dt><b>-t</b>, <b>--transfer</b></dt> 
<dd>Perform a ray transfer matrix analysis. The results (namely, the computed focal plane offset and the effective focal length) are written to the standard output.</dd>
</dl> <h3>Exporting geometry:</h3>
<dl> 
<dt><b>-d</b>, <b>--output-scad</b> &lt;openscad-file&gt;</dt> 
<dd>Exports the geometry of the input optical setup to an OpenSCAD file. This 3D model of the setup can then be viewed by running `openscad` whose input is the output this process.</dd> 
<dt><b>-e</b>, <b>--output-eps</b> &lt;encapsulated-postscript-file&gt;</dt> 
<dd>Exports the geometry of the input optical setup to an encapsulated PostScript file. This PostScript image can be considered as a planar diagram of the lens system. If <b>-s</b> or <b>--spot-aperture</b> is defined, then rays are also drawn according to the specifications following these command-line switches.</dd>
</dl> <h3>Determination of point-spread function:</h3>
<dl> 
<dt><b>-z</b>, <b>--psf-half-size</b> &lt;half-size&gt;</dt> 
<dd>The half size of the output point-spread function. If this parameter is, for example, 3, then the resolution of the output point-spread function will be 7x7. In general, if the parameter is H, then the output point-spread function will have a resolution of (2H+1)x(2H+1). Note that the pixel scale of this computed point-spread function is defined by <b>-x</b> or <b>--scale</b>.</dd>
</dl> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;apal@szofi.net&gt;, see also https://fitsh.net/.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 1996, 2002, 2004-2008, 2010-2016, 2018-2020; Pal, Andras &lt;apal@szofi.net&gt;</p>
