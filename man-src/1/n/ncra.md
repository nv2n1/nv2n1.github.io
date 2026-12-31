---

title: "ncra(1)"
name: "ncra"
section: "1"
letter: "n"
url: "/docs/linux/man/1-ncra/"
description: "ncra – netCDF Record Averager"
---

<p>ncra – netCDF Record Averager</p> <h2>SYNTAX</h2>
<p>ncra [-3] [-4] [-5] [-6] [-7] [-A] [--bfr <i>sz_byt</i>] [-C] [-c] [--cb <i>y1,y2,m1,m2,tpd</i>] [--cmp <i>cmp_sng</i>] [--cnk_byt <i>sz_byt</i>] [--cnk_csh <i>sz_byt</i>] [--cnk_dmn <i>nm,sz_lmn</i>] [--cnk_map <i>map</i>] [--cnk_min <i>sz_byt</i>] [--cnk_plc <i>plc</i>] [--cnk_scl <i>sz_lmn</i>] [-D <i>dbg_lvl</i>] [-d <i>dim</i>,[ <i>min</i>][,[ <i>max</i>]][, <i>stride</i>[[,[ <i>subcycle</i>[[,[ <i>interleave</i>]]]]]] [--dbl|flt] [-F] [--fl_fmt=fmt] [-G <i>gpe_dsc</i>] [-g <i>grp</i>[,...]] [--gaa <i>att_name=</i> <i>att_val</i>]] [--gad <i>att1</i>[,...]] [-H] [-h] [--hdf] [--hdr_pad <i>sz_byt</i>] [--hpss_try] [-L <i>dfl_lvl</i>] [-l <i>path</i>] [--mro] [--msa] [-N] [-n <i>loop</i>] [--no_cll_msr] [--no_cll_mth] [--no_frm_trm] [--no_tmp_fl] [-O] [-p <i>path</i>] [--prm_int] [--prw <i>wgt_arr</i>] [--qnt <i>var1</i>[, <i>var2</i>[,...]]= <i>prc</i>]] [--qnt_alg <i>alg_nm]</i> [-R] [-r] [--ram_all] [--rec_apn] [-t <i>thr_nbr</i>] [--uio] [--unn] [-v <i>var</i>[,...]] [-w <i>wgt</i>] [-X <i>box</i>] [-x] [-Y <i>prg_nm</i>] [-y <i>op_typ</i>] <i>input-files</i> <i>output-file</i></p> <h2>DESCRIPTION</h2>
<p><b>ncra</b> averages record variables across an arbitrary number of input files. The record dimension is retained as a degenerate (size 1) dimension in the output variables.</p>
<p>Input files may vary in size, but each must have a record dimension. The record coordinate, if any, should be monotonic for (or else non-fatal warnings may be generated). Hyperslabs of the record dimension which include more than one file are handled correctly. <b>ncra</b> supports the <i>stride</i> argument to the <b>-d</b> hyperslab option for the record dimension only, <i>stride</i> is not supported for non-record dimensions.</p>
<p><b>ncra</b> weights each record (e.g., time slice) in the <i>input-files</i> equally. <b>ncra</b> does not attempt to see if, say, the <b>time</b> coordinate is irregularly spaced and thus would require a weighted average in order to be a true time average.</p> <h2>EXAMPLES</h2>
<p>Average files <b>85.nc</b>, <b>86.nc</b>,  ...  <b>89.nc</b> along the record dimension, and store the results in <b>8589.nc</b>:</p>
<p>ncra 85.nc 86.nc 87.nc 88.nc 89.nc 8589.nc
<br/>
ncra 8[56789].nc 8589.nc
<br/>
ncra -n 5,2,1 85.nc 8589.nc</p><p>These three methods produce identical answers.</p><p>Assume the files <b>85.nc</b>, <b>86.nc</b>,  ...  <b>89.nc</b> each contain a record coordinate <i>time</i> of length 12 defined such that the third record in <b>86.nc</b> contains data from March 1986, etc. NCO knows how to hyperslab the record dimension across files. Thus, to average data from December, 1985 through February, 1986:</p>
<p>ncra -d time,11,13 85.nc 86.nc 87.nc 8512_8602.nc
<br/>
ncra -F -d time,12,14 85.nc 86.nc 87.nc 8512_8602.nc</p><p>The file <b>87.nc</b> is superfluous, but does not cause an error. The <b>-F</b> turns on the Fortran (1-based) indexing convention. The following uses the <i>stride</i> option to average all the March temperature data from multiple input files into a single output file</p><p>ncra -F -d time,3,,12 -v temperature 85.nc 86.nc 87.nc 858687_03.nc</p>
<p>Assume the <i>time</i> coordinate is incrementally numbered such that January, 1985 = 1 and December, 1989 = 60. Assuming <b>??</b> only expands to the five desired files, the following averages June, 1985--June, 1989:</p>
<p>ncra -d time,6.,54. ??.nc 8506_8906.nc</p>
 <h2>AUTHOR</h2>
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
