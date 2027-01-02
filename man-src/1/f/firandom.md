---
title: "firandom(1)"
name: "firandom"
section: "1"
letter: "f"
url: "/docs/linux/man/1-firandom/"
description: "firandom – generates artificial object lists and simulated images"
---

<p>firandom – generates artificial object lists and simulated images</p> <h2>SYNOPSIS</h2>
<pre><code>firandom [options] [-o|--output &lt;output&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>The main purpose of this program is to generate artificial object lists and/or artificial (astronomical) images.</p> <h2>OPTIONS</h2> <h3>General options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Gives general summary about the command line options.</dd> 
<dt><b>--long-help</b>, <b>--help-long</b></dt> 
<dd>Gives a detailed list of command line options.</dd> 
<dt><b>--wiki-help</b>, <b>--help-wiki</b>, <b>--mediawiki-help</b>, <b>--help-mediawiki</b></dt> 
<dd>Gives a detailed list of command line options in Mediawiki format.</dd> 
<dt><b>--version</b>, <b>--version-short</b>, <b>--short-version</b></dt> 
<dd>Gives some version information about the program.</dd>
</dl> <h3>Creating artificial object lists:</h3>
<dl> 
<dt><b>-l</b>, <b>--list</b> &lt;list&gt;</dt> 
<dd>Specifications for object list. The &quot;list&quot; parameter should be a set of comma separated tags, which can either be a value declaration or a repeat count followed by an expression between square brackets giving specifications for individual objects to be added to the list, also in the form of value declaration. The value declaration has the sintax of &lt;variable&gt;=&lt;value&gt;, where the variables can be the following:</dd> 
<dt>f</dt> 
<dd>full width at half magnitude (FWHM) of the stellar profiles to be created</dd> 
<dt>e</dt> 
<dd>ellipticity of the stellar profiles</dd> 
<dt>p</dt> 
<dd>position angle of the stellar profiles</dd> 
<dt>s</dt> 
<dd>sigma parameter for the stellar profile (FWHM is roughly 2.35 * sigma)</dd> 
<dt>d</dt> 
<dd>delta (plus-shaped deviance) parameter for the stellar profile</dd> 
<dt>k</dt> 
<dd>kappa (cross-shaped deviance) parameter for the stellar profile</dd> 
<dt>S</dt> 
<dd>Gaussian momenum (a.k.a. profile sharpness parameter) for the stellar profile (S=1/sigma^2)</dd> 
<dt>D</dt> 
<dd>plus-shaped momentum for the stellar profile</dd> 
<dt>K</dt> 
<dd>cross-shaped momentum for the stellar profile</dd> 
<dt>x</dt> 
<dd>normalized X coordinate of the profile centroid (using the standard normalization)</dd> 
<dt>X</dt> 
<dd>absolute X coordinate of the profile centroid</dd> 
<dt>y</dt> 
<dd>normalized y coordinate of the profile centroid (using the standard normalization)</dd> 
<dt>Y</dt> 
<dd>absolute Y coordinate of the profile centroid</dd> 
<dt>m</dt> 
<dd>magnitude of the stellar object</dd> 
<dt>i</dt> 
<dd>flux of the stellar object</dd>
</dl>
<p>One can use only one of the three equivalent set of profile shape parameters (i.e. f/e/p, s/d/k or S/D/K). See some more detailed documentation about these parameters. In the expressions which are in the square brackets, one can use arbitrary arithmetic expressions, using the standard basic arithmetical operators, elementary functions and the functions r(lo,hi) and g(mean,sigma) which results an uniformly distrbuted random number between &quot;lo&quot; and &quot;hi&quot; and a Gaussian random number with the specified &quot;mean&quot; and &quot;sigma&quot; (standard deviation), respectively. In the expressions for magnitude or intensity, one can use the previously defined values for the centroid coordinates too. The variable &quot;n&quot; is increased between 0 and the repeat count during the evaluation of the square bracket expressions.</p>
<dl> 
<dt><b>--output-list</b> &lt;list file&gt;</dt> 
<dd>Name of the list file where the object list created by the subsequent <b>--list</b> options are saved.</dd> 
<dt><b>--fep</b>, <b>--fep-output</b></dt> 
<dd>Save the shape parameters as FWHM, ellipticity and position angle to the output list file.</dd> 
<dt><b>--sdk</b>, <b>--sdk-output</b></dt> 
<dd>Save the shape parameters as sigma, delta and kappa to the output list file.</dd> 
<dt><b>--SDK</b>, <b>--SDK-output</b></dt> 
<dd>Save the shape parameters as Gaussian momenta to the output list file.</dd>
</dl> <h3>Creating artificial images:</h3>
<dl> 
<dt><b>-s</b>, <b>--size</b> &lt;sx&gt;,&lt;sy&gt;</dt> 
<dd>Size of the image to be created.</dd> 
<dt><b>-b</b>, <b>--bitpix</b> &lt;bitpix&gt;</dt> 
<dd>Standard FITS output bitpix value.</dd> 
<dt><b>-D</b>, <b>--data</b> &lt;spec&gt;</dt> 
<dd>Output pixel data format specification.</dd> 
<dt><b>-m</b>, <b>--sky</b> &lt;sky&gt;</dt> 
<dd>Sky (background level) for the image. This can be either a constant or an arbitrary function of the x, y, X and Y coordinates (see above) for a backgroud with shows systematic variations. One can use the previously discussed r(lo,hi) and g(mean,sigma) functions, in order to add some sort of noise to the background.</dd> 
<dt><b>-d</b>, <b>--sky-noise</b> &lt;noise&gt;</dt> 
<dd>Additional Gaussian noise, equivalent to the term &quot;+g(&lt;noise&gt;,0)&quot; added after the background level expression.</dd> 
<dt><b>--photon-noise</b>, <b>--no-photon-noise</b></dt> 
<dd>Emulate or disable the effect of photon noise on the individual stellar objects.</dd> 
<dt><b>-l</b>, <b>--list</b> &lt;list&gt;</dt> 
<dd>Specifications for object list (see above).</dd> 
<dt><b>-L</b>, <b>--input-list</b> &lt;list file&gt;</dt> 
<dd>Name of the input list file from which the coordinates, shape parameters and intensities are read for the individual objects.</dd> 
<dt><b>--col-xy</b> &lt;colx&gt;,&lt;coly&gt;</dt> 
<dd>Column indices for X and Y (absolute) centroid coordinates.</dd> 
<dt><b>--col-flux</b> &lt;flux column&gt;</dt> 
<dd>Column index for flux (intensity).</dd> 
<dt><b>--col-mag</b> &lt;magnitude column&gt;</dt> 
<dd>Column index for astronomical magnitude, see also <b>--mag-flux</b>.</dd> 
<dt><b>--col-shape</b> &lt;profile width&gt;,[&lt;profile shape 1&gt;,&lt;profile shape 2&gt;]</dt> 
<dd>Column indices for stellar profile parameters. Either 1 or 3 columns should be specified following this command line switch. One shape parameter is interpreted as a profile size parameter where the 2 additional (optional) shape parameters describe the deviation from the symmetric profile. See also options <b>--fep</b>, <b>--sdk</b> or <b>--SDK</b> for more details.</dd> 
<dt><b>--fep</b>, <b>--fep-input</b></dt> 
<dd>Interpret the shape parameters read from the input list file as FWHM, ellipticity and position angle.</dd> 
<dt><b>--sdk</b>, <b>--sdk-input</b></dt> 
<dd>Interpret the shape parameters read from the input list file as the sigma, delta and kappa parameters.</dd> 
<dt><b>--SDK</b>, <b>--SDK-input</b></dt> 
<dd>Interpret the shape parameters read from the input list file as the Gaussian momenta parameters.</dd> 
<dt><b>-S</b>, <b>--input-sky</b>, <b>--input-background</b>, <b>--input-image</b> &lt;sky list file&gt;</dt> 
<dd>Name of the input file containing the sky level. This file should contain at least three columns: the two pixel coordinates and the sky vaule. See also <b>--col-pixel</b> and <b>--col-value</b>.</dd> 
<dt><b>--col-pixel</b> &lt;colx&gt;,&lt;coly&gt;</dt> 
<dd>Column indices for X and Y (absolute) pixel coordinates.</dd> 
<dt><b>--col-value</b> &lt;sky value column&gt;</dt> 
<dd>Column index for sky value (intensity).</dd> 
<dt><b>--mag-flux</b> &lt;mag&gt;,&lt;flux&gt;</dt> 
<dd>Magnitude - flux conversion level. The specified magnitude will be equivalent to the specified flux level.</dd> 
<dt><b>--integral</b>, <b>--no-monte-carlo</b></dt> 
<dd>Draw the stellar profiles to the image using exact integration.</dd> 
<dt><b>--monte-carlo</b>, <b>--no-integral</b></dt> 
<dd>Draw the stellar profiles to the image using a Monte-Carlo way. Note that using this Monte-Carlo method without additional photon noise emulation would result assymetric stellar profiles even when the profile would be symmetric. Use this option only when the <b>--photon-noise</b> option is also used, therefore the profiles are strained with photon noise either.</dd> 
<dt><b>--noise-suppression</b> &lt;level&gt;</dt> 
<dd>If the profiles are drawn using exact integration, the profiles would be infintely large since an analytical Gaussian profile is positive on the whole image domain. In order to limit the integration boundaries, this level limits the size of the integration domain, by the following way. The expected level of the objects's own photon noise at the edges of the integration domain is smaller by this factor at least than the flux level. Higher suppression level results larger integration domain. In the case of additional photon noise, the default value of 10000.0 is satisfactory. For images with no photon noise, this level should be increased appropriately.</dd> 
<dt><b>--quantize</b>, <b>--no-quantize</b></dt> 
<dd>Quantize the output images to integers or not. Note that altering this option yields somehow the same as when the bitpix value is altered.</dd> 
<dt><b>--adus</b>, <b>--no-electrons</b></dt> 
<dd>Use the input fluxes as ADUs instead of electrons (default).</dd> 
<dt><b>--electrons</b>, <b>--no-adus</b></dt> 
<dd>Use the input fluxes as electrons insead of ADUs.</dd> 
<dt><b>-g</b>, <b>--gain</b> &lt;gain&gt;</dt> 
<dd>Electron/ADU ratio (gain).</dd>
</dl> <h3>Random seeds:</h3>
<dl> 
<dt><b>--seed</b> &lt;seed&gt;|auto</dt> 
<dd>Generic random seed for `firandom`. A literal &quot;auto&quot; argument yields a random seed derived from random sources available on the architecture (<i>/dev/urandom</i>, current time).</dd> 
<dt><b>--seed-noise</b> &lt;seed&gt;|auto</dt> 
<dd>Specific random seed for creating background noise.</dd> 
<dt><b>--seed-spatial</b> &lt;seed&gt;|auto</dt> 
<dd>Specific random seed for creating random spatial coordinates, i.e. the random seed for functions in the <b>--list</b> arguments.</dd> 
<dt><b>--seed-photon</b> &lt;seed&gt;|auto</dt> 
<dd>Specific random seed for photon noise.</dd>
</dl> <h3>Command line argument combinations:</h3>
<dl> 
<dt><b>--list</b> &lt;list&gt; <b>--output-list</b> &lt;list file&gt;</dt> 
<dd>This combination creates only a list file based on the <b>--list</b> arguments.</dd> 
<dt><b>--input-list</b> &lt;list file&gt; <b>--output-list</b> &lt;list file&gt;</dt> 
<dd>This combination just filters and copies the relevant contents from the input list to the output list. The shape parameters might be converted, for example <b>--SDK-input</b> <b>--fep-output</b> would convert Gaussian momenta to FWHM, ellipticity and position angle.</dd> 
<dt><b>--list</b> &lt;list&gt; <b>--output</b> &lt;output image&gt; [--output-list &lt;list file&gt;]</dt> 
<dd>This combination creates an artificial list of sources and then creates an artificial image with this newly created set of objects. By default, the list itself (incl. the centroid coordinates, shape parameters and intensities) is not saved unless an output list file is given.</dd> 
<dt><b>--input-list</b> &lt;list file&gt; <b>--list</b> &lt;list&gt;</dt> 
<dd>This combination is invalid, the centroid list must either be read from a file or created by the program invocation but lists cannot be merged this way. In such case, save the object list to a separete file and merge the files using standard tools.</dd>
</dl> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;apal@szofi.net&gt;, see also https://fitsh.net/.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 1996, 2002, 2004-2008, 2010-2016, 2018-2020; Pal, Andras &lt;apal@szofi.net&gt;</p>
