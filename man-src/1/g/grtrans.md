---
title: "grtrans(1)"
name: "grtrans"
section: "1"
letter: "g"
url: "/docs/linux/man/1-grtrans/"
description: "grtrans – transforming coordinate lists or fitting such transformations"
---

<p>grtrans – transforming coordinate lists or fitting such transformations</p> <h2>SYNOPSIS</h2>
<pre><code>grtransh [options] &lt;input&gt; [-o &lt;output&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>The main purpose of the program `grtrans` is to transform coordinate lists and fit transfomrations to input data. The transformation can be one of the following methods. 1. Evaluate polynomial functions (with arbitrary order)of two independent values. 2. Two dimensional spherical projection (converting to RA/DEC or longitude/latitude values to projected coordinates on a given tangent plane. 3. Two dimensional spherical de-projection (converting tangent planar coordinates to RA/DEC or longitude/latitude values). 4. Compose arbitrary polynomial functions of two independent values with arbitrary two-dimensional affine (or linear) transformations. The program also can be used to fit functions, namely fit the coefficients of arbitrary-order polynomial functions of two independent values or fit WCS distortion parameters.</p> <h2>OPTIONS</h2> <h3>General administrative options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Give general summary about the command line options.</dd> 
<dt><b>--long-help</b>, <b>--help-long</b></dt> 
<dd>Gives a detailed list of command line options.</dd> 
<dt><b>--wiki-help</b>, <b>--help-wiki</b>, <b>--mediawiki-help</b>, <b>--help-mediawiki</b></dt> 
<dd>Gives a detailed list of command line options in Mediawiki format.</dd> 
<dt><b>--version</b>, <b>--version-short</b>, <b>--short-version</b></dt> 
<dd>Give some version information about the program.</dd> 
<dt><b>-C</b>, <b>--comment</b></dt> 
<dd>Comment the output.</dd>
</dl> <h3>Options for input/output specification:</h3>
<dl> 
<dt>&lt;inputfile&gt;, <b>-i</b> &lt;inputile&gt;, <b>--input</b> &lt;inputfile&gt;</dt> 
<dd>Name of the input file. If this switch is omitted, the input is read from stdin (specifying some input is mandatory).</dd> 
<dt><b>-o</b> &lt;output&gt;, <b>--output</b> &lt;output&gt;, <b>--output-matched</b> &lt;output&gt;</dt> 
<dd>Name of the output file, if the program was used for transforming coordinate lists.</dd> 
<dt><b>-T</b>, <b>--input-transformation</b> &lt;output-transformation-file&gt;</dt> 
<dd>Name of the input transformation file (see also the notes below).</dd> 
<dt><b>--output-transformation</b> &lt;output-transformation-file&gt;</dt> 
<dd>Name of the output file containing the fitted geometrical transformation, in human-readable format (see also the notes below).</dd>
</dl>
<p>In all of the above input/output file specifications, the replacement of the file name by &quot;-&quot; (a single minus sign) forces the reading from stdin or writing to stdout. Note that all parts of the any line after &quot;#&quot; (hashmark) are treated as a comment, therefore ignored. Note that there is no explicit switch for distinguishing between the fitting and the evaluating purposes of the program. If <b>--input-transformation</b> has been specified, the program implies that the user wants to evaluate a function described by this existing transformation file. On the other hand, if <b>--output-transformation</b> has been specified, the program fits the parameters of the function and stores the resulted transformation file as it specified by the argument of this option. In other words, if no WCS or spherical (de)projection declared by the directives of <b>--wcs</b>, one of these two switches should be given in the command line.</p> <h3>General options for fitting polynomial coefficients:</h3>
<dl> 
<dt><b>--col-xy</b> &lt;x&gt;,&lt;y&gt;</dt> 
<dd>Column indices for the independent values. In the current implementation, grtrans can only fit polynomial functions of exactly 2 independent variables. Lines where these columns do not contain valid real numbers are excluded.</dd> 
<dt><b>--col-fit</b> &lt;&gt;[,&lt;&gt;[,&lt;&gt;]...]</dt> 
<dd>Column indices for the dependent values. In the current implementation, grtrans can only fit 2 dimensional polynomial functions to arbitrary dimensional data. The dimension of the fitted data is specified indirectly, by the number of column indices specified after this switch.</dd> 
<dt><b>-a</b> &lt;order&gt;, <b>--order</b> &lt;order&gt;</dt> 
<dd>Order of the fitted polynomial function. It can be any positive integer.</dd> 
<dt><b>-n</b> &lt;N&gt;, <b>--iterations</b> &lt;N&gt;; <b>-r</b> &lt;S&gt;, <b>--rejection-level</b> &lt;S&gt;</dt> 
<dd>These switches specify the total number of rejection iterations of outlyer points and the rejection level in sigma units. By default, no rejection is applied, therefore all valid lines are used.</dd> 
<dt><b>--col-weight</b> &lt;w&gt;</dt> 
<dd>Column index for optional weights. If specified, this column should contain a valid non-negative real number which is used as a weight during the least-squares fit.</dd> 
<dt><b>--weight</b> [magnitude],[power=&lt;P&gt;]</dt> 
<dd>These directives specify the weights which are used during the fit of the functions or transformations. For example, in practice it is useful in the following situation. We try to match star lists, then the fainter stars are believed to have higher astrometrical errors, therefore they should have smaller influence in the fit. We can take the weights from a given colum, specified by the index after <b>--col-weight</b> (see above). The weights can be derived from stellar magnitudes, if so, specify &quot;magnitude&quot; to convert the read values in magnitude to flux. The real weights then is the &quot;power&quot;th power of the flux. The default value of the &quot;power&quot; is 1, however, for the maximum-likelihood estimation of an assumed Gaussian distribution, the weights should be the second power of the fluxes.</dd> 
<dt><b>-ot</b>, <b>--output-transformation</b> &lt;output-transformation-file&gt;</dt> 
<dd>Name of the output transformation file containing the result of the fit (see above).</dd>
</dl> <h3>General options for transformation or function evaluation:</h3>
<dl> 
<dt><b>--input-transformation</b> &lt;input-transformation-file&gt;</dt> 
<dd>Name of the input transformation file containing the desired transformation (see above).</dd> 
<dt><b>--reverse</b>, <b>--inverse</b></dt> 
<dd>Perform inverse transformation. This is a valid option only if the dimension of the fitted function is the same as the dimension of the independent variables (namely, 2, because in the actual implementation the latter can only be 2).</dd> 
<dt><b>--col-xy</b> &lt;x&gt;,&lt;y&gt;</dt> 
<dd>Column indices for the independent values. In the current implementation, `grtrans` can only fit polynomial functions of exactly 2 independent variables. Lines where these columns do not contain valid real numbers are excluded.</dd> 
<dt><b>--col-out</b> &lt;&gt;[,&lt;&gt;[,&lt;&gt;]...]</dt> 
<dd>Column indices for the evaluated output variables. The number of indices listed here should be the same as the number of independent functions stored in the input transformation file.</dd>
</dl> <h3>General options for transformation composition:</h3>
<dl> 
<dt><b>--input-transformation</b> &lt;input-transformation-file&gt;</dt> 
<dd>Name of the input transformation file.</dd> 
<dt><b>--scale</b> &lt;s&gt;</dt> 
<dd>Scale factor.</dd> 
<dt><b>--offset</b> &lt;dx&gt;,&lt;dy&gt;</dt> 
<dd>Shift. The affine transformation with which the input transformation is composed is going to be: x'=dx+s*x, y'=dy+s*y.</dd> 
<dt><b>--output-transformation</b> &lt;output-transformation-file&gt;</dt> 
<dd>Name of the output transformation file containing the result of the composition.</dd>
</dl> <h3>Options for spherical projection and deprojection:</h3>
<dl> 
<dt><b>--proj</b>, <b>--project</b> [sin|arc|tan],ra=&lt;R&gt;,dec=&lt;D&gt;,[roll=&lt;F&gt;],[max=&lt;max_distance&gt;],[qr=&lt;R&gt;,qi=&lt;I&gt;,qj=&lt;J&gt;,qk=&lt;K&gt;],[degrees|radians|scale=&lt;S&gt;</dt> 
<dd>This set of directives specify the common parameters of the spherical projection or deprojection. The &quot;sin&quot;, &quot;arc&quot; and &quot;tan&quot; directives set the type of projection to orthographic, arc and gnomonic, respectively. The values after &quot;ra&quot; and &quot;dec&quot; (&lt;R&gt; and &lt;D&gt;) specify the center of the projection (right ascension and declination, respectively, in degrees). The optional parameter &lt;F&gt; is for the roll angle (in degrees). The &quot;degrees&quot;, &quot;radians&quot; or the &quot;scale=&lt;S&gt;&quot; directives specify the scaling of the output. The directive &quot;degrees&quot; is equivalent to set &quot;scale=57.29577951308232087721&quot; (180 over \Pi), this is the default. The directive &quot;radians&quot; is equivalent to set &quot;scale=1&quot;. Alternatively to the right ascension, declination and roll parameterization, one can use quaternion-based pointing here by specifying qr, qi, qj, qk for the real, and the three imaginary components, respectively.By default, this projection tries to compute the projected coordinates for all of the positions presented in the input list. However, it might yield unexpected results in certain cases (e.g. an input list on a nearly full sphere and orthographic projection). One can use the &quot;max=&lt;max_distance&gt;&quot; parameter to filter objects beyond this maximum distance.</dd> 
<dt><b>--col-radec</b> &lt;r&gt;,&lt;d&gt;</dt> 
<dd>Column indices for RA and DEC values. This option implies projection.</dd> 
<dt><b>--col-pixel</b> &lt;x&gt;,&lt;y&gt;</dt> 
<dd>Column indices for X and Y projected values. This option implies deprojection.</dd> 
<dt><b>--col-out</b> &lt;&gt;,&lt;&gt;</dt> 
<dd>Column indices for the output values (which are X and Y for projection and RA, DEC for deprojection).</dd>
</dl> <h3>Options for fitting WCS information:</h3>
<dl> 
<dt><b>--wcs</b> [sin|arc|tan],ra=&lt;R&gt;,dec=&lt;D&gt;,order=&lt;order&gt;</dt> 
<dd>This set of directives specify the common parameters of WCS fitting. The projection can be orthographic, arc or gnomonic (however, there are dosens of projections implemented in the FITS WCS system, but for practical purposes, such projections seem to be more than enough). The center of the fit is set by &quot;ra&quot; and &quot;dec&quot; (RA and DEC, in degrees). The distortion order is specified by order. Note that the RA and DEC values specified here can only be an assumed values, however, the larger the optical distortions are, the better to have RA and DEC values close to the optical axis.</dd> 
<dt><b>--col-ref</b> &lt;&gt;,&lt;&gt;</dt> 
<dd>Column indices for the RA and DEC values.</dd> 
<dt><b>--col-fit</b> &lt;&gt;,&lt;&gt;</dt> 
<dd>Column indices for the pixel values.</dd>
</dl>
<p>Note that in this case, the set of the appropriate FITS keyword=value pairs are written directly stdout, not in the file specified by the options <b>--output</b> or <b>--output-transformation</b>.</p> <h2>EXAMPLES</h2>
<p>Here is an example for a complete astrometry problem which demonstrates the proper usage of the programs grmatch and grtrans. Let us assume that we have 1/ a reference star catalogue, named &quot;catalog.dat&quot;, a file with four columns: the first is the identifier of the star, the second and third are the celestial coordinates (RA and DEC, in degrees), and the last is the magnitude of the stars; 2/ an astronomical image, named &quot;img.fits&quot; (not crucial for the astrometry itself, it is required only by the demonstration of the export of FITS WCS headers); and 3/ a list of decected stars (from &quot;img.fits&quot;), named &quot;img.star&quot;, a file with three columns: the first two are the pixel coordinates and the third is an estimation of the flux (in ADUs, not in magnitudes).</p>
<p>Let us also denote the celestial coordinates of the center of the image by R and D, the RA and DEC values, in degrees and, for example let R=220 and D=25, a field in the Bootes. Let us also assume that the size of our field (both the catalog and the list of the deceted stars) is 3 degrees and there are approximately 4000-4000 stars both in the reference catalog and in the list of the detected stars. Because we have such a large amount of stars, one can use only a fraction of them for triangulation.</p>
<p>The first step is to make a projection from the sky, centered around the center of our image:</p>
<dl> 
 
<dd>grtrans --input catalog.dat --proj tan,degrees,ra=220,dec=25 --col-radec 2,3 --col-out 5,6 --output img.proj</dd>
</dl>
<p>The second step is the point matching:</p>
<dl> 
 
<dd>grmatch --reference img.proj --col-ref 5,6 --col-ref-ordering -4 --input img.star --col-inp 1,2 --col-inp-ordering +3 --match-points --order 4 --triangulation auto,unitarity=0.01,maxnumber=1000,conformable --max-distance 1 --weight reference,column=4,magnitude,power=2 --comment --output-transformation img.trans</dd>
</dl>
<p>This grmach invocation matches the stars from projected reference catalog, &quot;img.proj &quot; and the detected stars. The &quot;--order 4&quot; specifies a fourth-order polynomial fit, which is, in practice, good for a field with the size of 3 degrees. The directives after &quot;--weight&quot; makes the magnitudes taken from the reference file to be used as a weight for fitting. This invocation yields one new file, &quot;img.trans&quot; which stores the fitted 4th-order polynomial transformation which transforms the projected coordinates to the system of the image.</p>
<p>The next step is the astrometrical transformation, we create a &quot;local&quot; catalog, which is the original catalog extended with the proper X and Y plate coordinates:</p>
<dl> 
 
<dd>grtrans --input img.proj --col-xy 5,6 --input-transformation img.trans --col-out 7,8 --output img.cat</dd>
</dl>
<p>This invocation yields an other new file, &quot;img.cat&quot; which has 8 columns. The first six columns are the same as it was in &quot;img.proj&quot; (identifier, RA, DEC, magnitude and projected X, Y coordinates), the last two colums are the fitted plate coordinates. Then, the proper WCS headers can be determined by the following call:</p>
<dl> 
 
<dd>grtrans --input img.cat --col-ref 2,3 --col-fit 7,8 --wcs tan,order=4,ra=220,dec=25 &gt;img.wcs</dd>
</dl>
<p>The newly created file, img.wcs contains the FITS &quot;keyword&quot;=&quot;value&quot; pairs, which can be exported to &quot;img.fits&quot; to have a standard header extended by the WCS information. For exporting, the program fiheader(1) can be used:</p>
<dl> 
 
<dd>fiheader img.fits --rewrite --update &quot;$(cat img.wcs)&quot;</dd>
</dl>
<p>Note that the last two grtrans calls can be replaced by a single pipeline, when the file img.cat is not created:</p>
<dl> 
 
<dd>grtrans --input img.proj --col-xy 5,6 --input-transformation img.trans --col-out 7,8 --output - | grtrans --input - --col-ref 2,3 --col-fit 7,8 --wcs tan,order=4,ra=220,dec=25 &gt;img.wcs</dd>
</dl> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;apal@szofi.net&gt;, see also https://fitsh.net/.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 1996, 2002, 2004-2008, 2010-2016, 2018-2020; Pal, Andras &lt;apal@szofi.net&gt;</p>
