---
title: "fistar(1)"
name: "fistar"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fistar/"
description: "fistar – detecting and characterizing point-like sources"
---

<p>fistar – detecting and characterizing point-like sources</p> <h2>SYNOPSIS</h2>
<pre><code>fistar [options] &lt;input&gt; [-o|--output &lt;output&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>The main purpose of this program is to detect and extract sources (i.e. star-like objects) from astronomical images. The source detection and extraction are based on three major steps. First, pixel groups are derived which are possibly belong to the sources (these preliminary detections are callad source &quot;candidates&quot;). Second, these candidates are modelled with some sort of analytic model funcion, in order to derive more precise centroid coordinates and shape parameters. The last step is to extract the point-spread function (PSF) for the image, based on the detected and modelled sources. Basically, the input for this program must be an astronomical image while the output is the list of detected and extracted sources and their respective characteristics.</p> <h2>OPTIONS</h2> <h3>General options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Gives general summary about the command line options.</dd> 
<dt><b>--long-help</b>, <b>--help-long</b></dt> 
<dd>Gives a detailed list of command line options.</dd> 
<dt><b>--wiki-help</b>, <b>--help-wiki</b>, <b>--mediawiki-help</b>, <b>--help-mediawiki</b></dt> 
<dd>Gives a detailed list of command line options in Mediawiki format.</dd> 
<dt><b>--version</b>, <b>--version-short</b>, <b>--short-version</b></dt> 
<dd>Gives some version information about the program.</dd> 
<dt><b>-i</b>, <b>--input</b> &lt;image file&gt;</dt> 
<dd>Name of input file from which the sources are extracted.</dd> 
<dt><b>-o</b>, <b>--output</b> &lt;data file&gt;</dt> 
<dd>Name of the data file where the list of the extracted sources and their respective characteristics are written.</dd>
</dl> <h3>Basic source detection and characterization options:</h3>
<dl> 
<dt><b>-t</b>, <b>--threshold</b> &lt;threshold&gt;</dt> 
<dd>Detection peak threshold, in ADUs.</dd> 
<dt><b>-f</b>, <b>--flux-threshold</b> &lt;flux threshold&gt;</dt> 
<dd>Detection flux threshold, in ADUs.</dd> 
<dt><b>--algorithm</b> &lt;algorithm&gt;</dt> 
<dd>Source cadidate extraction algorithm. It can be &quot;uplink&quot; (default) or &quot;parabolapeak&quot;.</dd> 
<dt><b>-p</b>, <b>--prominence</b> &lt;prominence&gt;</dt> 
<dd>Critical relative prominence parameter used in the &quot;uplink&quot; algorithm. The default is to use no prominence based pixel grouping.</dd> 
<dt><b>-r</b>, <b>--shrink</b> &lt;shrink factor&gt;</dt> 
<dd>Shrink factor applied before star candidate detection. The image is shrunk by this specific factor and after the detection, the candidate coordinates are multiplied by this value.</dd> 
<dt><b>--only-candidates</b></dt> 
<dd>Do not involve any analitic model funcion during the derivation of the centroid coordinates and shape parameters, but derive these from some sort of simple pixel statistics.</dd> 
<dt><b>--model</b> &lt;model&gt;[order=&lt;order&gt;]</dt> 
<dd>Analytic model function used in the second stage of source extraction. This can be &quot;gauss&quot; (symmetic Gaussian profile), &quot;elliptic&quot; (assymetric Gaussian profile) and &quot;deviated&quot; (Gaussian profile multiplied by a polynomial up to the specified order).</dd> 
<dt><b>--iterations</b> symmetric=&lt;n&gt;,general=&lt;n&gt;</dt> 
<dd>The number of Levenberg-Marquardt iterations during the analytic model fit. The fit is done in two substeps, first the symmetric profile parameters are derived only, which step is followed by the fit for all of the shape parameters.</dd> 
<dt><b>-s</b>, <b>--sort</b> {x|y|peak|fwhm|amp|flux|noise|s/n}</dt> 
<dd>Sort the output list of extracted sources by X or Y coordinate, peak flux (no background level subtracted), profile FWHM, peak intensity (background level is subtracted), total flux, noise level or signal-to-noise ratio; respectively.</dd> 
<dt><b>--mag-flux</b> &lt;mag&gt;,&lt;flux&gt;</dt> 
<dd>Magnitude - flux conversion level. The specified magnitude will be equivalent to the specified flux level.</dd> 
<dt><b>-M</b>, <b>--input-mask</b> &lt;image file&gt;</dt> 
<dd>Input mask file to co-add to the mask of the input image. Useful for marking pixels to be excluded from source extraction process beyond the ones which are previously marked in the input image.</dd> 
<dt><b>-F</b>, <b>--format</b> &lt;format&gt;</dt> 
<dd>Comma separated list of format tags, for formatting the output list of extracted sources. Each row represents an extracted source while the format specified here defines the quantities listed in each row of the output file. See &quot;Format tags&quot; for more details.</dd>
</dl> <h3>Format tags:</h3>
<dl> 
<dt>id</dt> 
<dd>An unique identifier for the source (an integer number, in fact).</dd> 
<dt>ix</dt> 
<dd>Integer X coordinate for the centroid pixel</dd> 
<dt>iy</dt> 
<dd>Integer Y coordinate for the centroid pixel</dd> 
<dt>x</dt> 
<dd>Centroid X coordinate in native coordinate convention.</dd> 
<dt>y</dt> 
<dd>Centroid Y coordinate in native coordinate convention.</dd> 
<dt>bg</dt> 
<dd>Background level</dd> 
<dt>amp</dt> 
<dd>Peak amplitude</dd> 
<dt>S</dt> 
<dd>Gaussian momenum for the stellar profile (S=1/sigma^2)</dd> 
<dt>D</dt> 
<dd>plus-shaped momentum for the stellar profile</dd> 
<dt>K</dt> 
<dd>cross-shaped momentum for the stellar profile</dd> 
<dt>sigma</dt> 
<dd>sigma parameter for the stellar profile (FWHM is roughly 2.35 * sigma)</dd> 
<dt>delta</dt> 
<dd>delta (plus-shaped deviance) parameter for the stellar profile</dd> 
<dt>kappa</dt> 
<dd>kappa (cross-shaped deviance) parameter for the stellar profile</dd> 
<dt>fwhm</dt> 
<dd>full width at half magnitude (FWHM) of the stellar profile</dd> 
<dt>ellip</dt> 
<dd>ellipticity of the stellar profile</dd> 
<dt>pa</dt> 
<dd>position angle of the stellar profile</dd> 
<dt>flux</dt> 
<dd>Total flux of the source</dd> 
<dt>nosie</dt> 
<dd>Noise level of the source</dd> 
<dt>s/n</dt> 
<dd>Signal-to-noise ratio of the detection</dd> 
<dt>magnitude</dt> 
<dd>Brightness of the source in magnitudes (see also <b>--mag-flux</b>)</dd> 
<dt>cx</dt> 
<dd>Candidate centroid X coordinate (derived from pixel flux statistics).</dd> 
<dt>cy</dt> 
<dd>Candidate centroid Y coordinate (derived from pixel flux statistics).</dd> 
<dt>cbg</dt> 
<dd>Background level for the source candidate</dd> 
<dt>camp</dt> 
<dd>Peak amplitude of the source candidate</dd> 
<dt>cmax</dt> 
<dd>Maximum intensity on the source cadidate</dd> 
<dt>cs</dt> 
<dd>Gaussian momenum for the source cadidate, derived from pixel flux statistics</dd> 
<dt>cd</dt> 
<dd>plus-shaped momentum for the source cadidate, derived from pixel flux statistics</dd> 
<dt>ck</dt> 
<dd>cross-shaped momentum for the source cadidate, derived from pixel flux statistics</dd> 
<dt>npix</dt> 
<dd>number of pixels assigned to the detetcted source</dd>
</dl> <h3>Obtaining the point-spread function (PSF):</h3>
<dl> 
<dt><b>--psf</b> &lt;parameters&gt;</dt> 
<dd>Comma-separated list of parameters related to the PSF fitting:</dd> 
<dt>grid=&lt;grid&gt;</dt> 
<dd>subgrid size for the PSF</dd> 
<dt>halfsize=&lt;half size&gt;</dt> 
<dd>half-size of the PSF stamp, the full size of the stamp will always be 2*&lt;half size&gt;+1 and the PSF itself is centered at the center of the central pixel.</dd> 
<dt>order=&lt;order&gt;</dt> 
<dd>order of spatial variations in the PSF</dd> 
<dt>symmetrize</dt> 
<dd>symmetrize the resulting PSF (i.e. fit a symmetric PSF instead of a normal one)</dd> 
<dt>spline</dt> 
<dd>use a spline interpolation during the determination of the PSF</dd> 
<dt><b>--output-psf</b> &lt;output PSF FITS file&gt;</dt> 
<dd>Name of the output file where the PSF is saved in FITS format. The PSF is stored in a 3 dimensional (a.k.a. &quot;data cube&quot;) structure where the z-axis is for the various polynomial coefficients describing the spatially varied PSF.</dd>
</dl> <h3>Alternate sources for object candidates:</h3>
<dl> 
<dt><b>-C</b>, <b>--input-cadidates</b> &lt;cadidate list file&gt;</dt> 
<dd>Name of input cadidate list file. If such a file is defined in the command line, the cadidates are not searched by the build-in algorithms. Instead, the centroids are read from this file and the pixels for each object are defined within a certain radius from this centroid (see <b>-r</b>|--cadidate-radius also). The role of this option is twofold. First, it is suitable if only some of the sources have to be modelled with an analytic function; second, PSF determination can be done only a previously cleaned list of sources, in the case when there might be contaminating sources too.</dd> 
<dt><b>-r</b>, <b>--candidate-radius</b> &lt;radius&gt;</dt> 
<dd>This option defines a distance, where pixels within this are assigned to the candidate.</dd> 
<dt><b>--col-xy</b> &lt;colx&gt;,&lt;coly&gt;</dt> 
<dd>Column indices for X and Y centroid coordinates.</dd>
</dl> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;apal@szofi.net&gt;, see also https://fitsh.net/.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 1996, 2002, 2004-2008, 2010-2016, 2018-2020; Pal, Andras &lt;apal@szofi.net&gt;</p>
