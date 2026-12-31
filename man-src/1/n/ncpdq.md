---

title: "ncpdq(1)"
name: "ncpdq"
section: "1"
letter: "n"
url: "/docs/linux/man/1-ncpdq/"
description: "ncpdq – netCDF Permute Dimensions Quickly, Pack Data Quietly..."
---

<p>ncpdq – netCDF Permute Dimensions Quickly, Pack Data Quietly...</p> <h2>SYNTAX</h2>
<p>ncpdq [-3] [-4] [-5] [-6] [-7] [-A] [-a <i>dim</i>[,...]] [--bfr <i>sz_byt</i>]<i>[-C]</i>[-c] [--cmp <i>cmp_sng</i>] [--cnk_byt <i>sz_byt</i>]<i>[--cnk_csh</i> <i>sz_byt</i>]<i>[--cnk_dmn</i> <i>nm,sz_lmn</i>] [--cnk_map <i>map</i>] [--cnk_min <i>sz_byt</i>] [--cnk_plc <i>plc</i>] [--cnk_scl <i>sz_lmn</i>]<i>[-D</i> <i>dbg_lvl</i>] [-d <i>dim</i>,[ <i>min</i>][,[ <i>max</i>]]] [-F] [--fl_fmt=fmt] [-G <i>gpe_dsc</i>] [-g <i>grp</i>[,...]] [--gaa <i>att_name=</i> <i>att_val</i>]] [--gad <i>att1</i>[,...]] [-H] [-h] [--hdf] [--hdr_pad <i>sz_byt</i>]<i>[--hpss_try]</i> [-L <i>dfl_lvl</i>] [-l <i>path</i>] [-M <i>pck_map</i>] [--mrd] [--msa] [--no_cll_msr] [--no_frm_trm] [--no_tmp_fl] [-O] [-o <i>output-file</i>] [-P <i>pck_plc</i>] [-p <i>path</i>] [--qnt <i>var1</i>[, <i>var2</i>[,...]]= <i>prc</i>]] [--qnt_alg <i>alg_nm]</i> [-R] [-r] [--ram_all] [-t <i>thr_nbr</i>] [-U] [--uio] [--unn] [-v <i>var</i>[,...]] [-X <i>box</i>] [-x] <i>input-file</i> [ <i>output-file</i> ]</p> <h2>DESCRIPTION</h2>
<p><b>ncpdq</b> packs or re-shapes variables in <i>input-file</i> and stores them in <i>output-file.</i> Which variables to pack/unpack are determined by the packing policy encoded in the <i>pck_plc</i> argument to the <b>-P</b> switch. Valid <i>pck_plc</i> options are <i>all_new,</i> <i>all_xst,</i> <i>xst_new,</i> and <i>upk.</i> The numeric type of variable to pack or re-pack a variable to is determined by the packing map encoded in the <i>pck_map</i> argument to the <b>-M</b> switch. Valid <i>pck_map</i> options are <i>flt_byt,</i> <i>flt_sht,</i> <i>hgh_byt,</i> <i>hgh_sht,</i> and <i>nxt_lsr.</i></p>
<p><b>ncpdq</b> re-shapes variables in <i>input-file</i> by re-ordering and/or reversing dimensions specified in the dimension list. The dimension list is a comma separated list of dimension names, optionally prefixed by negative signs, that follow the <b>-a</b> switch. To re-order variables by a subset of their dimensions, specify these dimensions in a comma-separated list following <b>-a</b>, e.g., <b>-a lon,lat</b>. To reverse a dimension, prefix its name with a negative sign in the dimension list, e.g., <b>-a -lat</b>. Re-ordering and reversal may be performed simultaneously, e.g., <b>-a lon,-lat,time,-lev</b>.</p>
<p>Users may specify any permutation of dimensions, including permutations which change the record dimension identity. The record dimension is re-ordered like any other dimension. The record dimension is always the most slowly varying dimension in a record variable. The specified re-ordering will fail if it requires creating more than one record dimension amongst all the output variables.</p>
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
