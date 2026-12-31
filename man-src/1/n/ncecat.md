---

title: "ncecat(1)"
name: "ncecat"
section: "1"
letter: "n"
url: "/docs/linux/man/1-ncecat/"
description: "ncecat – netCDF Ensemble Concatenator"
---

<p>ncecat – netCDF Ensemble Concatenator</p> <h2>SYNTAX</h2>
<p>ncecat [-3] [-4] [-5] [-6] [-7] [-A] [--bfr <i>sz_byt</i>]<i>[-C]</i>[-c] [--cmp <i>cmp_sng</i>] [--cnk_byt <i>sz_byt</i>]<i>[--cnk_csh</i> <i>sz_byt</i>]<i>[--cnk_dmn</i> <i>nm,sz_lmn</i>] [--cnk_map <i>map</i>] [--cnk_min <i>sz_byt</i>] [--cnk_plc <i>plc</i>] [--cnk_scl <i>sz_lmn</i>]<i>[-D</i> <i>dbg_lvl</i>] [-d <i>dim</i>,[ <i>min</i>][,[ <i>max</i>]]] [-F] [--fl_fmt=fmt] [-G <i>gpe_dsc</i>] [-g <i>grp</i>[,...]] [--gaa <i>att_name=</i> <i>att_val</i>]] [--gad <i>att1</i>[,...]] [--gag] [-H] [-h] [--hdr_pad <i>sz_byt</i>]<i>[--hpss_try]</i> [-L <i>dfl_lvl</i>] [-l <i>path</i>] [-M] [--mrd] [--msa] [-n <i>loop</i>] [--no_cll_msr] [--no_frm_trm] [--no_tmp_fl] [-O] [-p <i>path</i>] [--qnt <i>var1</i>[, <i>var2</i>[,...]]= <i>prc</i>]] [--qnt_alg <i>alg_nm]</i> [-R] [-r] [--ram_all] [-t <i>thr_nbr</i>] [-u <i>ulm_nm</i>] [--uio] [--unn] [-v <i>var</i>[,...]] [-X <i>box</i>] [-x] <i>input-files</i> <i>output-file</i></p> <h2>DESCRIPTION</h2>
<p><b>ncecat</b> concatenates an arbitrary number of input files into a single output file. Input files are glued together by creating a record dimension in the output file. Input files must be the same size. Each input file is stored consecutively as a single record in the output file. Each variable (except coordinate variables) in each input file becomes one record in the same variable in the output file. Coordinate variables are not concatenated, they are instead simply copied from the first input file to the output-file. Thus, the size of the output file is the sum of the sizes of the input files.</p>
<p>Consider five realizations, <b>85a.nc</b>, <b>85b.nc</b>,<b>...</b> <b>85e.nc</b> of 1985 predictions from the same climate model. Then <b>ncecat 85?.nc 85_ens.nc</b> glues the individual realizations together into the single file, <b>85_ens.nc</b>. If an input variable was dimensioned [ <b>lat</b>, <b>lon</b>], it will have dimensions [ <b>record</b>, <b>lat</b>, <b>lon</b>] in the output file. A restriction of <b>ncecat</b> is that the hyperslabs of the processed variables must be the same from file to file. Normally this means all the input files are the same size, and contain data on different realizations of the same variables.</p> <h2>EXAMPLES</h2>
<p>Consider a model experiment which generated five realizations of one year of data, say 1985. You can imagine that the experimenter slightly perturbs the initial conditions of the problem before generating each new solution. Assume each file contains all twelve months (a seasonal cycle) of data and we want to produce a single file containing all the seasonal cycles. Here the numeric filename suffix denotes the experiment number (<i>not</i> the month):</p>
<p>ncecat 85_01.nc 85_02.nc 85_03.nc 85_04.nc 85_05.nc 85.nc
<br/>
ncecat 85_0[1-5].nc 85.nc
<br/>
ncecat -n 5,2,1 85_01.nc 85.nc</p><p>These three commands produce identical answers. The output file, <b>85.nc</b>, is five times the size as a single <i>input-file</i>. It contains 60 months of data (which might or might not be stored in the record dimension, depending on the input files).</p> <h2>AUTHOR</h2>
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
