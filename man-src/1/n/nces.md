---

title: "nces(1)"
name: "nces"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nces/"
description: "nces – netCDF Ensemble Statistics"
---

<p>nces – netCDF Ensemble Statistics</p> <h2>SYNTAX</h2>
<p>nces [-3] [-4] [-5] [-6] [-7] [-A] [--bfr <i>sz_byt</i>] [-C] [-c] [--cb <i>y1,y2,m1,m2,tpd</i>] [--cnk_byt <i>sz_byt</i>] [--cnk_csh <i>sz_byt</i>] [--cnk_dmn <i>nm,sz_lmn</i>] [--cnk_map <i>map</i>] [--cnk_min <i>sz_byt</i>] [--cnk_plc <i>plc</i>] [--cnk_scl <i>sz_lmn</i>] [-D <i>dbg_lvl</i>] [-d <i>dim</i>,[ <i>min</i>][,[ <i>max</i>]]] [--dbl|flt] [-F] [--fl_fmt=fmt] [-G <i>gpe_dsc</i>] [-g <i>grp</i>[,...]] [-h] [--hdf] [--hdr_pad <i>sz_byt</i>] [-L <i>dfl_lvl</i>] [-l <i>path</i>] [--msa] [-N] [-n <i>loop</i>] [--no_cll_msr] [--no_frm_trm] [--no_tmp_fl] [--nsm_sfx <i>grp_sfx</i>] [-O] [-p <i>path</i>] [--ppc <i>var1</i>[, <i>var2</i>[,...]]= <i>prc</i>]] [-R] [-r] [--ram_all] [-t <i>thr_nbr</i>] [--uio] [--unn] [-v <i>var</i>[,...]] [-X <i>box</i>] [-x] [-y <i>op_typ</i>] <i>input-files</i> <i>output-file</i></p> <h2>DESCRIPTION</h2>
<p><b>nces</b> performs gridpoint averages of variables across an arbitrary number (an <i>ensemble</i>) of input files, with each file receiving an equal weight in the average. Each variable in the <i>output-file</i> will be the same size as the same variable in any one of the in the <i>input-files</i>, and all <i>input-files</i> must be the same size. Whereas <b>ncra</b> only performs averages over the record dimension (e.g., time), and weights each record in the record dimension evenly, <b>nces</b> averages entire files, and weights each file evenly. All dimensions, including the record dimension, are treated identically and preserved in the <i>output-file</i>.</p>
<p>The file is the logical unit of organization for the results of many scientific studies. Often one wishes to generate a file which is the gridpoint average of many separate files. This may be to reduce statistical noise by combining the results of a large number of experiments, or it may simply be a step in a procedure whose goal is to compute anomalies from a mean state. In any case, when one desires to generate a file whose properties are the mean of all the input files, then <b>nces</b> is the operator to use. <b>nces</b> assumes coordinate variable are properties common to all of the experiments and so does not average them across files. Instead, <b>nces</b> copies the values of the coordinate variables from the first input file to the output file.</p> <h2>EXAMPLES</h2>
<p>Consider a model experiment which generated five realizations of one year of data, say 1985. You can imagine that the experimenter slightly perturbs the initial conditions of the problem before generating each new solution. Assume each file contains all twelve months (a seasonal cycle) of data and we want to produce a single file containing the ensemble average (mean) seasonal cycle. Here the numeric filename suffix denotes the experiment number (<i>not</i> the month):</p>
<p>nces 85_01.nc 85_02.nc 85_03.nc 85_04.nc 85_05.nc 85.nc
<br/>
nces 85_0[1-5].nc 85.nc
<br/>
nces -n 5,2,1 85_01.nc 85.nc</p><p>These three commands produce identical answers. The output file, <b>85.nc</b>, is the same size as the inputs files. It contains 12 months of data (which might or might not be stored in the record dimension, depending on the input files), but each value in the output file is the average of the five values in the input files.</p><p>In the previous example, the user could have obtained the ensemble average values in a particular spatio-temporal region by adding a hyperslab argument to the command, e.g.,</p>
<p>nces -d time,0,2 -d lat,-23.5,23.5 85_??.nc 85.nc</p><p>In this case the output file would contain only three slices of data in the <i>time</i> dimension. These three slices are the average of the first three slices from the input files. Additionally, only data inside the tropics is included.</p> <h2>AUTHOR</h2>
<p><b>NCO</b> manual pages written by Charlie Zender and originally formatted by Brian Mays.</p>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;http://sf.net/bugs/?group_id=3331&gt;.</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 1995-present Charlie Zender <br/> This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
 <h2>SEE ALSO</h2>
<p>The full documentation for <b>NCO</b> is maintained as a Texinfo manual called the <b>NCO Users Guide.</b> Because <b>NCO</b> is mathematical in nature, the documentation includes TeX-intensive portions not viewable on character-based displays. Hence the only complete and authoritative versions of the <b>NCO Users Guide</b> are the PDF (recommended), DVI, and Postscript versions at &lt;http://nco.sf.net/nco.pdf&gt;, &lt;http://nco.sf.net/nco.dvi&gt;, and &lt;http://nco.sf.net/nco.ps&gt;, respectively. HTML and XML versions are available at &lt;http://nco.sf.net/nco.html&gt; and &lt;http://nco.sf.net/nco.xml&gt;, respectively.</p>
<p>If the <b>info</b> and <b>NCO</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info nco</b></dd>
</dl>
<p>should give you access to the complete manual, except for the TeX-intensive portions.</p>
<p><b><a href="/docs/linux/man/1-ncap2/">ncap2</a></b>(1), <b><a href="/docs/linux/man/1-ncatted/">ncatted</a></b>(1), <b><a href="/docs/linux/man/1-ncbo/">ncbo</a></b>(1), <b>ncclimo</b>(1), <b><a href="/docs/linux/man/1-nces/">nces</a></b>(1), <b><a href="/docs/linux/man/1-ncecat/">ncecat</a></b>(1), <b><a href="/docs/linux/man/1-ncflint/">ncflint</a></b>(1), <b>ncz2psx</b>(1), <b><a href="/docs/linux/man/1-ncks/">ncks</a></b>(1), <b><a href="/docs/linux/man/1-nco/">nco</a></b>(1), <b><a href="/docs/linux/man/1-ncpdq/">ncpdq</a></b>(1), <b><a href="/docs/linux/man/1-ncra/">ncra</a></b>(1), <b><a href="/docs/linux/man/1-ncrcat/">ncrcat</a></b>(1), <b>ncremap</b>(1), <b><a href="/docs/linux/man/1-ncrename/">ncrename</a></b>(1), <b><a href="/docs/linux/man/1-ncwa/">ncwa</a></b>(1)</p>
 <h2>HOMEPAGE</h2>
<p>The <b>NCO</b> homepage at &lt;http://nco.sf.net&gt; contains more information.</p>
