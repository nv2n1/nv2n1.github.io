---

title: "ncbo(1)"
name: "ncbo"
section: "1"
letter: "n"
url: "/docs/linux/man/1-ncbo/"
description: "ncbo – netCDF Binary Operator"
---

<p>ncbo – netCDF Binary Operator</p> <h2>SYNTAX</h2>
<p>ncbo [-3] [-4] [-5] [-6] [-7] [-A] [--bfr <i>sz_byt</i>]<i>[-C]</i>[-c] [--cmp <i>cmp_sng</i>] [--cnk_byt <i>sz_byt</i>]<i>[--cnk_csh</i> <i>sz_byt</i>]<i>[--cnk_dmn</i> <i>nm,sz_lmn</i>] [--cnk_map <i>map</i>] [--cnk_min <i>sz_byt</i>] [--cnk_plc <i>plc</i>] [--cnk_scl <i>sz_lmn</i>]<i>[-D</i> <i>dbg_lvl</i>] [-d <i>dim</i>,[ <i>min</i>][,[ <i>max</i>]]] [-F] [--fl_fmt=fmt] [-G <i>gpe_dsc</i>] [-g <i>grp</i>[,...]] [--gaa <i>att_name=</i> <i>att_val</i>]] [--gad <i>att1</i>[,...]] [-H] [-h] [--hdf] [--hdr_pad <i>sz_byt</i>]<i>[--hpss_try]</i> [-L <i>dfl_lvl</i>] [-l <i>path</i>] [--msa] [--no_cll_msr] [--no_frm_trm] [--no_tmp_fl] [-O] [-p <i>path</i>] [--qnt <i>var1</i>[, <i>var2</i>[,...]]= <i>prc</i>]] [--qnt_alg <i>alg_nm]</i> [-R] [-r] [--ram_all] [-t <i>thr_nbr</i>] [--uio] [--unn] [-v <i>var</i>[,...]] [-X <i>box</i>] [-x] <i>file_1</i> <i>file_2</i> <i>file_3</i></p> <h2>DESCRIPTION</h2>
<p><b>ncbo</b> subtracts variables in <i>file_2</i> from the corresponding variables (those with the same name) in <i>file_1</i> and stores the results in <i>file_3</i>. Variables in <i>file_2</i> are <i>broadcast</i> to conform to the corresponding variable in <i>file_1</i> if necessary. Broadcasting a variable means creating data in non-existing dimensions from the data in existing dimensions. For example, a two dimensional variable in <i>file_2</i> can be subtracted from a four, three, or two (but not one or zero) dimensional variable (of the same name) in <b>file_1</b>. This functionality allows the user to compute anomalies from the mean. Note that variables in <i>file_1</i> are <i>not</i> broadcast to conform to the dimensions in <i>file_2</i>. Thus, <b>ncbo</b>, the number of dimensions, or <i>rank</i>, of any processed variable in <i>file_1</i> must be greater than or equal to the rank of the same variable in <i>file_2</i>. Furthermore, the size of all dimensions common to both <i>file_1</i> and <i>file_2</i> must be equal.</p>
<p>When computing anomalies from the mean it is often the case that <i>file_2</i> was created by applying an averaging operator to a file with the same dimensions as <i>file_1</i>, if not <i>file_1</i> itself. In these cases, creating <i>file_2</i> with <b>ncra</b> rather than <b>ncwa</b> will cause the <b>ncbo</b> operation to fail. For concreteness say the record dimension in <b>file_1</b> is <b>time</b>. If <i>file_2</i> were created by averaging <i>file_1</i> over the <b>time</b> dimension with the <b>ncra</b> operator rather than with the <b>ncwa</b> operator, then <i>file_2</i> will have a <b>time</b> dimension of size 1 rather than having no <b>time</b> dimension at all In this case the input files to <b>ncbo</b>, <i>file_1</i> and <i>file_2</i>, will have unequally sized <b>time</b> dimensions which causes <b>ncbo</b> to fail. To prevent this from occurring, use <b>ncwa</b> to remove the <b>time</b> dimension from <i>file_2</i>. An example is given below.</p>
<p><b>ncbo</b> will never difference coordinate variables or variables of type <b>NC_CHAR</b> or <b>NC_BYTE</b>. This ensures that coordinates like (e.g., latitude and longitude) are physically meaningful in the output file, <i>file_3</i>. This behavior is hardcoded. <b>ncbo</b> applies special rules to some NCAR CSM fields (e.g., <b>ORO</b>). See <i>NCAR CSM Conventions</i> for a complete description. Finally, we note that <b>ncflint</b> (ncflint netCDF File Interpolator) can be also perform file subtraction (as well as addition, multiplication and interpolation).</p> <h2>EXAMPLES</h2>
<p>Say files <b>85_0112.nc</b> and <b>86_0112.nc</b> each contain 12 months of data. Compute the change in the monthly averages from 1985 to 1986:</p>
<p>ncbo 86_0112.nc 85_0112.nc 86m85_0112.nc</p>
<p>The following examples demonstrate the broadcasting feature of <b>ncbo</b>. Say we wish to compute the monthly anomalies of <b>T</b> from the yearly average of <b>T</b> for the year 1985. First we create the 1985 average from the monthly data, which is stored with the record dimension <b>time</b>.</p>
<p>ncra 85_0112.nc 85.nc
<br/>
ncwa -O -a time 85.nc 85.nc</p><p>The second command, <b>ncwa</b>, gets rid of the <b>time</b> dimension of size 1 that <b>ncra</b> left in <b>85.nc</b>. Now none of the variables in <b>85.nc</b> has a <b>time</b> dimension. A quicker way to accomplish this is to use <b>ncwa</b> from the beginning:</p><p>ncwa -a time 85_0112.nc 85.nc</p><p>We are now ready to use <b>ncbo</b> to compute the anomalies for 1985:</p><p>ncbo -v T 85_0112.nc 85.nc t_anm_85_0112.nc</p><p>Each of the 12 records in <b>t_anm_85_0112.nc</b> now contains the monthly deviation of <b>T</b> from the annual mean of <b>T</b> for each gridpoint.</p><p>Say we wish to compute the monthly gridpoint anomalies from the zonal annual mean. A <i>zonal mean</i> is a quantity that has been averaged over the longitudinal (or <i>x</i>) direction. First we use <b>ncwa</b> to average over longitudinal direction <b>lon</b>, creating <b>xavg_85.nc</b>, the zonal mean of <b>85.nc</b>. Then we use <b>ncbo</b> to subtract the zonal annual means from the monthly gridpoint data:</p>
<p>ncwa -a lon 85.nc xavg_85.nc
<br/>
ncbo 85_0112.nc xavg_85.nc tx_anm_85_0112.nc</p><p>Assuming <b>85_0112.nc</b> has dimensions <b>time</b> and <b>lon</b>, this example only works if <b>xavg_85.nc</b> has no <b>time</b> or <b>lon</b> dimension.</p><p>As a final example, say we have five years of monthly data (i.e., 60 months) stored in <b>8501_8912.nc</b> and we wish to create a file which contains the twelve month seasonal cycle of the average monthly anomaly from the five-year mean of this data. The following method is just one permutation of many which will accomplish the same result. First use <b>ncwa</b> to create the file containing the five-year mean:</p>
<p>ncwa -a time 8501_8912.nc 8589.nc</p><p>Next use <b>ncbo</b> to create a file containing the difference of each month's data from the five-year mean:</p><p>ncbo 8501_8912.nc 8589.nc t_anm_8501_8912.nc</p><p>Now use <b>ncks</b> to group the five January anomalies together in one file, and use <b>ncra</b> to create the average anomaly for all five Januarys. These commands are embedded in a shell loop so they are repeated for all twelve months:</p><p>foreach idx (01 02 03 04 05 06 07 08 09 10 11 12)
<br/>
ncks -F -d time,,,12 t_anm_8501_8912.nc foo.
<br/>
ncra foo. t_anm_8589_.nc
<br/>
end</p><p>Note that <b>ncra</b> understands the <b>stride</b> argument so the two commands inside the loop may be combined into the single command</p><p>ncra -F -d time,,,12 t_anm_8501_8912.nc foo.</p><p>Finally, use <b>ncrcat</b> to concatenate the 12 average monthly anomaly files into one twelve-record file which contains the entire seasonal cycle of the monthly anomalies:</p><p>ncrcat t_anm_8589_??.nc t_anm_8589_0112.nc</p>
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
 <h2>HOMEPAGE</h2>
<p>The <b>NCO</b> homepage at &lt;http://nco.sf.net&gt; contains more information.</p>
