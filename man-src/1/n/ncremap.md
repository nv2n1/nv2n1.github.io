---
title: "ncremap(1)"
name: "ncremap"
section: "1"
letter: "n"
url: "/docs/linux/man/1-ncremap/"
description: "ncremap – netCDF Remapper"
---

<p>ncremap – netCDF Remapper</p> <h2>SYNTAX</h2>
<p>ncremap [-3] [-4] [-5] [-6] [-7] [-a <i>alg_typ</i>] [--a2o] [--add_fll] [--alg_lst] [--area_dgn] [--bfr_sz= <i>sz_byt</i>] [--cmp_sng= <i>cmp_sng</i>] [-D <i>dbg_lvl</i>] [-d <i>dst_fl</i>] [--devnull= <i>dvn_flg</i>] [--dt_sng= <i>dt_sng</i>] [--fl_fmt= <i>fmt]</i> [--d2f] [--dpt] [--dpt_fl <i>dpt_fl</i>] [--esmf_typ= <i>esmf_typ</i>] [-G <i>grd_sng</i>] [-g <i>grd_fl</i>] [-I <i>in_drc</i>] [-i <i>in_fl</i>] [-j <i>job_nbr</i>] [-L <i>dfl_lvl</i>] [-M] [-m <i>map_fl</i>] [--mpi_nbr= <i>mpi_nbr</i>] [--mpi_pfx= <i>mpi_pfx</i>] [--mpt_mss] [--msh_fl= <i>msh_fl</i>] [--msk_apl] [--msk_dst= <i>msk_dst</i>] [--msk_out= <i>msk_out</i>] [--msk_src= <i>msk_src</i>] [--mss_val= <i>mss_val</i>] [-n <i>nco_usr</i>] [--nm_dst= <i>nm_dst</i>] [--nm_src= <i>nm_src</i>] [--no_cll_msr] [--no_frm_trm] [--no_permute] [--npo] [-O <i>out_drc</i>] [-o <i>output-file</i>] [-P <i>prc_typ</i>] [-p <i>par_typ</i>] [--pdq_opt= <i>pdq_opt</i>] [--preserve= <i>prs_stt</i>] [--qnt_opt= <i>qnt_opt</i>] [-R <i>rgr_opt</i>] [--ps_nm <i>ps_nm</i>] [--ps_rtn] [--rrg_bb_wesn= <i>bb_wesn</i>] [--rrg_dat_glb= <i>dat_glb</i>] [--rrg_grd_glb= <i>grd_glb</i>] [--rrg_grd_rgn= <i>grd_rgn</i>] [--rrg_rnm_sng= <i>rnm_sng</i>] [-s <i>grd_src</i>] [--sgs_frc= <i>sgs_frc</i>] [--sgs_msk= <i>sgs_msk</i>] [--sgs_nrm= <i>sgs_nrm</i>] [--skl_fl = <i>skl_fl]</i> [--stdin] [--no_stdin] [--stg_grd] [--no_stg_grd] [-T <i>drc_tmp</i>] [-t <i>thr_nbr</i>] [-U] [-u <i>unq_sfx</i>] [--ugrid_fl= <i>ugrid_fl]</i> [--uio] [-V <i>rgr_var</i>] [-v <i>var_lst</i>] [--vrb_lvl= <i>vrb_lvl</i>] [--version] [--vrt_in <i>vrt.nc</i>] [--vrt_out <i>vrt.nc</i>] [--vrt_nm <i>vrt_nm</i>] [--vrt_ntp= <i>vrt_ntp</i>] [--vrt_xtr= <i>vrt_xtr</i>] [-W <i>wgt_opt</i>] [-w <i>wgt_cmd</i>] [-x <i>xtn_lst</i>] [--xcl_var ] [--xtr_nsp= <i>xtr_nsp</i>] [--xtr_xpn= <i>xtr_xpn</i>] <i>input-file(s)</i> [ <i>output-file</i>]</p>

 <h2>DESCRIPTION</h2>
<p><b>ncremap</b> remaps the data in the <i>input-file</i> file(s) to the grid specified by (in descending order of precedence) <i>map_fl ,</i> <i>dst_fl,</i> <i>grd_dst, or</i> <i>grd_sng.</i> If invoked with a single <i>input-file</i> then the regridded file will be written to <i>output-file.</i> If invoked with multiple input files, then the regridded version of each will be written with its original filename to <i>out_drc.</i></p>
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
