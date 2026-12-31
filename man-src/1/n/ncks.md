---

title: "ncks(1)"
name: "ncks"
section: "1"
letter: "n"
url: "/docs/linux/man/1-ncks/"
description: "ncks – netCDF Kitchen Sink"
---

<p>ncks – netCDF Kitchen Sink</p> <h2>SYNTAX</h2>
<p>ncks [-3] [-4] [-5] [-6] [-7] [-A] [-a] [--area_wgt] [-b <i>bnr_fl]</i> [--bfr <i>sz_byt</i>] [-C] [-c] [--cal] [--cdl] [--chk_bnd] [--chk_chr] [--chk_map] [--chk_mss] [--chk_nan] [--chk_xtn] [--cmp <i>cmp_sng</i>] [--cnk_byt <i>sz_byt</i>] [--cnk_csh <i>sz_byt</i>] [--cnk_dmn <i>nm,sz_lmn</i>] [--cnk_map <i>map</i>] [--cnk_min <i>sz_byt</i>] [--cnk_plc <i>plc</i>] [--cnk_scl <i>sz_lmn</i>] [-D dbg_lvl] [-d <i>dim</i>,[ <i>min</i>][,[ <i>max</i>]][,[ <i>stride</i>]]] [-F] [--fl_fmt=fmt] [--fix_rec_dmn <i>dim</i>] [--fmt_val <i>fmt</i>] [--fpe] [-G <i>gpe_dsc</i>] [-g <i>grp</i>[,...]] [--gaa <i>att_name=</i> <i>att_val</i>]] [--gad <i>att1</i>[,...]] [--grp_xtr_var_xcl] [-H] [-h] [--hdn] [--hdr_pad <i>sz_byt</i>] [--hpss_try] [--hrz_s1d <i>hrz.nc</i>] [--is_hrz <i>var</i>] [--json] [--jsn_fmt <i>lvl</i>] [-k] [-l <i>path</i>] [-M] [-m] [--map <i>map-file</i>] [--md5] [--mk_rec_dmn <i>dim</i>] [--msa] [--no_blank] [--no_cll_msr] [--no_frm_trm] [--no_tmp_fl] [-O] [-o <i>output-file</i>] [-P] [-p <i>path</i>] [--prn_fl <i>print-file</i>] [-Q] [-q] [--qnt <i>var1</i>[, <i>var2</i>[,...]]= <i>prc</i>]] [--qnt_alg <i>alg_nm]</i> [-R] [-r] [--rad] [--ram_all] [--rgr <i>key=</i> <i>val</i>] [--rnr <i>wgt</i>] [-s <i>format</i>] [--s1d] [-t <i>thr_nbr</i>] [-u] [--uio] [--unn] [-V] [-v <i>var</i>[,...]] [--vrt_in <i>vrt.nc</i>] [--vrt_out <i>vrt.nc</i>] [-X <i>box</i>] [-x] [--xml] <i>input-file</i> [ <i>output-file</i>]</p> <h2>DESCRIPTION</h2>
<p><b>ncks</b> combines every feature we could think of, except the kitchen sink, into one versatile utility to manipulate netCDF files. <b>ncks</b> extracts a subset of the data from <i>input-file</i> and either prints it as ASCII text to stdout, or writes (or pastes) it to <i>output-file</i>, or both.</p>
<p><b>ncks</b> will print netCDF data in ASCII format to <b>stdout</b>, like <b>ncdump</b>, but with these differences: <b>ncks</b> prints data in a tabular format intended to be easy to search for the data you want, one datum per screen line, with all dimension subscripts and coordinate values (if any) preceding the datum. Option <b>-s</b> allows the user the format the data using C-style format strings.</p>
<p>Options <b>-a</b>, <b>-F</b>, <b>-H</b>, <b>-M</b>, <b>-m</b>, <b>-Q</b>, <b>-q</b>, <b>-s</b>, <b>-u</b>, and <b>-V</b> control the formatted appearance of the data.</p>
<p><b>ncks</b> will extract (and optionally create a new netCDF file comprised of) only selected variable from the input file, like <b>ncextr</b> but with these differences: Only variables and coordinates may be specifically included or excluded---all global attributes and any attribute associated with an extracted variable will be copied to the screen and/or output netCDF file. Options <b>-c</b>, <b>-C</b>, <b>-v</b>, and <b>-x</b> control which variables are extracted.</p>
<p><b>ncks</b> will extract hyperslabs from the specified variables. In fact <b>ncks</b> implements the nccut specification exactly. Option <b>-d</b> controls the hyperslab specification.</p>
<p>Input dimensions that are not associated with any output variable will not appear in the output netCDF. This feature removes superfluous dimensions from a netCDF file.</p>
<p><b>ncks</b> will append variables and attributes from the <i>input-file</i> to <i>output-file</i> if <i>output-file</i> is a pre-existing netCDF file whose relevant dimensions conform to dimension sizes of <i>input-file</i>. The append features of <b>ncks</b> are intended to provide a rudimentary means of adding data from one netCDF file to another, conforming, netCDF file. When naming conflicts exists between the two files, data in <i>output-file</i> is usually overwritten by the corresponding data from <i>input-file</i>. Thus it is recommended that the user backup <i>output-file</i> in case valuable data is accidentally overwritten.</p>
<p>If <i>output-file</i> exists, the user will be queried whether to <i>overwrite</i>, <i>append</i>, or <i>exit</i> the <b>ncks</b> call completely. Choosing <i>overwrite</i> destroys the existing <i>output-file</i> and create an entirely new one from the output of the <b>ncks</b> call. Append has differing effects depending on the uniqueness of the variables and attributes output by <b>ncks</b>: If a variable or attribute extracted from <i>input-file</i> does not have a name conflict with the members of <i>output-file</i> then it will be added to <i>output-file</i> without overwriting any of the existing contents of <i>output-file</i>. In this case the relevant dimensions must agree (conform) between the two files; new dimensions are created in <i>output-file</i> as required. When a name conflict occurs, a global attribute from <i>input-file</i> will overwrite the corresponding global attribute from <i>output-file</i>. If the name conflict occurs for a non-record variable, then the dimensions and type of the variable (and of its coordinate dimensions, if any) must agree (conform) in both files. Then the variable values (and any coordinate dimension values) from <i>input-file</i> will overwrite the corresponding variable values (and coordinate dimension values, if any) in <i>output-file</i></p>
<p>Since there can only be one record dimension in a file, the record dimension must have the same name (but not necessarily the same size) in both files if a record dimension variable is to be appended. If the record dimensions are of differing sizes, the record dimension of <i>output-file</i> will become the greater of the two record dimension sizes, the record variable from <i>input-file</i> will overwrite any counterpart in <i>output-file</i> and fill values will be written to any gaps left in the rest of the record variables (I think). In all cases variable attributes in <i>output-file</i> are superseded by attributes of the same name from <i>input-file</i>, and left alone if there is no name conflict.</p>
<p>Some users may wish to avoid interactive <b>ncks</b> queries about whether to overwrite existing data. For example, batch scripts will fail if <b>ncks</b> does not receive responses to its queries. Options <b>-O</b> and <b>-A</b> are available to force overwriting existing files and variables, respectively.</p>
<p>Options specific to <b>ncks</b></p>
<p>The following list provides a short summary of the features unique to <b>ncks</b>.</p>
<dl> 
<dt><b>-a</b></dt> 
<dd>Do not alphabetize extracted fields. By default, the specified output variables are extracted, printed, and written to disk in alphabetical order. This tends to make long output lists easier to search for particular variables. Specifying <b>-a</b> results in the variables being extracted, printed, and written to disk in the order in which they were saved in the input file. Thus <b>-a</b> retains the original ordering of the variables.</dd> 
<dt><b>-d</b></dt> 
<dd><i>dim</i>,[ <i>min</i>][,[ <i>max</i>]][,[ <i>stride</i>]] Add <i>stride</i> argument to hyperslabber.</dd> 
<dt><b>-H</b></dt> 
<dd>Print data to screen. The default behavior is to print data to screen if no netCDF output file is specified. Use <b>-H</b> to print data to screen if a netCDF output is specified (the same behavior applies to <b>-m</b> ). Unless otherwise specified (with <b>-s</b>), each element of the data hyperslab is printed on a separate line containing the names, indices, and, values, if any, of all of the variables dimensions. The dimension and variable indices refer to the location of the corresponding data element with respect to the variable as stored on disk (i.e., not the hyperslab).</dd>
</dl>
<p>% ncks -H -C -v three_dmn_var in.nc
<br/>
lat[0]=-90 lev[0]=100 lon[0]=0 three_dmn_var[0]=0
<br/>
lat[0]=-90 lev[0]=100 lon[1]=90 three_dmn_var[1]=1
<br/>
lat[0]=-90 lev[0]=100 lon[2]=180 three_dmn_var[2]=2
<br/>
 ... 
<br/>
lat[1]=90 lev[2]=1000 lon[1]=90 three_dmn_var[21]=21
<br/>
lat[1]=90 lev[2]=1000 lon[2]=180 three_dmn_var[22]=22
<br/>
lat[1]=90 lev[2]=1000 lon[3]=270 three_dmn_var[23]=23</p><p>Printing the same variable with the <b>-F</b> option shows the same variable indexed with Fortran conventions</p><p>% ncks -F -H -C -v three_dmn_var in.nc
<br/>
lon(1)=0 lev(1)=100 lat(1)=-90 three_dmn_var(1)=0
<br/>
lon(2)=90 lev(1)=100 lat(1)=-90 three_dmn_var(2)=1
<br/>
lon(3)=180 lev(1)=100 lat(1)=-90 three_dmn_var(3)=2
<br/>
 ... </p><p>Printing a hyperslab does not affect the variable or dimension indices since these indices are relative to the full variable (as stored in the input file), and the input file has not changed. However, if the hyperslab is saved to an output file and those values are printed, the indices will change:</p><p>% ncks -H -d lat,90.0 -d lev,1000.0 -v three_dmn_var in.nc out.nc
<br/>
lat[1]=90 lev[2]=1000 lon[0]=0 three_dmn_var[20]=20
<br/>
lat[1]=90 lev[2]=1000 lon[1]=90 three_dmn_var[21]=21
<br/>
lat[1]=90 lev[2]=1000 lon[2]=180 three_dmn_var[22]=22
<br/>
lat[1]=90 lev[2]=1000 lon[3]=270 three_dmn_var[23]=23
<br/>
% ncks -H out.nc
<br/>
lat[0]=90 lev[0]=1000 lon[0]=0 three_dmn_var[0]=20
<br/>
lat[0]=90 lev[0]=1000 lon[1]=90 three_dmn_var[1]=21
<br/>
lat[0]=90 lev[0]=1000 lon[2]=180 three_dmn_var[2]=22
<br/>
lat[0]=90 lev[0]=1000 lon[3]=270 three_dmn_var[3]=23</p>
<dl> 
<dt><b>-M</b></dt> 
<dd>Print to screen the global metadata describing the file. This includes file summary information and global attributes.</dd> 
<dt><b>-m</b></dt> 
<dd>Print variable metadata to screen (similar to <b>ncdump -h</b>). This displays all metadata pertaining to each variable, one variable at a time.</dd> 
<dt><b>-Q</b></dt> 
<dd>Toggle printing of dimension indices and coordinate values when printing arrays. The name of each variable will appear flush left in the output. This is useful when trying to locate specific variables when displaying many variables with different dimensions. The mnemonic for this option is &quot;quiet&quot;.</dd> 
<dt><b>-s</b></dt> 
<dd><i>format</i> String format for text output. Accepts C language escape sequences and <b>printf()</b> formats.</dd> 
<dt><b>-u</b></dt> 
<dd>Accompany the printing of a variable's values with its units attribute, if it exists.</dd>
</dl> <h2>EXAMPLES</h2>
<p>View all data in netCDF <b>in.nc</b>, printed with Fortran indexing conventions:</p>
<p>ncks -H -F in.nc</p>
<p>Copy the netCDF file <b>in.nc</b> to file <b>out.nc</b>.</p>
<p>ncks -O in.nc out.nc</p><p>Now the file <b>out.nc</b> contains all the data from <b>in.nc</b>. There are, however, two differences between <b>in.nc</b> and <b>out.nc</b>. First, the <b>history</b> global attribute will contain the command used to create <b>out.nc</b>. Second, the variables in <b>out.nc</b> will be defined in alphabetical order. Of course the internal storage of variable in a netCDF file should be transparent to the user, but there are cases when alphabetizing a file is useful (see description of <b>-a</b> switch).</p><p>Print variable <b>three_dmn_var</b> from file <b>in.nc</b> with default notations. Next print <b>three_dmn_var</b> as an un-annotated text column. Then print <b>three_dmn_var</b> signed with very high precision. Finally, print <b>three_dmn_var</b> as a comma-separated list.</p>
<p>% ncks -H -C -v three_dmn_var in.nc
<br/>
lat[0]=-90 lev[0]=100 lon[0]=0 three_dmn_var[0]=0
<br/>
lat[0]=-90 lev[0]=100 lon[1]=90 three_dmn_var[1]=1
<br/>
 ... 
<br/>
lat[1]=90 lev[2]=1000 lon[3]=270 three_dmn_var[23]=23
<br/>
% ncks -s &quot;%f\n&quot; -H -C -v three_dmn_var in.nc
<br/>
0.000000
<br/>
1.000000
<br/>
 ... 
<br/>
23.000000
<br/>
% ncks -s &quot;%+16.10f\n&quot; -H -C -v three_dmn_var in.nc
<br/> +0.0000000000
<br/> +1.0000000000
<br/>
 ... 
<br/> +23.0000000000
<br/>
% ncks -s &quot;%f, &quot; -H -C -v three_dmn_var in.nc
<br/>
0.000000, 1.000000,  ... , 23.000000,</p><p>The second and third options are useful when pasting data into text files like reports or papers.</p><p>One dimensional arrays of characters stored as netCDF variables are automatically printed as strings, whether or not they are NUL-terminated, e.g.,</p>
<p>ncks -v fl_nm in.nc</p><p>The <b>%c</b> formatting code is useful for printing multidimensional arrays of characters representing fixed length strings</p><p>ncks -H -s &quot;%c&quot; -v fl_nm_arr in.nc</p><p>Using the <b>%s</b> format code on strings which are not NUL-terminated (and thus not technically strings) is likely to result in a core dump.</p><p>Create netCDF <b>out.nc</b> containing all variables, and any associated coordinates, except variable <b>time</b>, from netCDF <b>in.nc</b>:</p>
<p>ncks -x -v time in.nc out.nc</p>
<p>Extract variables <b>time</b> and <b>pressure</b> from netCDF <b>in.nc</b>. If <b>out.nc</b> does not exist it will be created. Otherwise the you will be prompted whether to append to or to overwrite <b>out.nc</b>:</p>
<p>ncks -v time,pressure in.nc out.nc
<br/>
ncks -C -v time,pressure in.nc out.nc</p><p>The first version of the command creates an <b>out.nc</b> which contains <b>time</b>, <b>pressure</b>, and any coordinate variables associated with <i>pressure</i>. The <b>out.nc</b> from the second version is guaranteed to contain only two variables <b>time</b> and <b>pressure</b>.</p><p>Create netCDF <b>out.nc</b> containing all variables from file <b>in.nc</b>. Restrict the dimensions of these variables to a hyperslab. Print (with <b>-H</b>) the hyperslabs to the screen for good measure. The specified hyperslab is: the sixth value in dimension <b>time</b>; the half-open range <i>lat</i> &lt;= 0.0 in coordinate <b>lat</b>; the half-open range <i>lon</i> &gt;= 330.0 in coordinate <b>lon</b>; the closed interval 0.3 &lt;= <i>band</i> &lt;= 0.5 in coordinate <b>band</b>; and cross-section closest to 1000.0 in coordinate <b>lev</b>. Note that limits applied to coordinate values are specified with a decimal point, and limits applied to dimension indices do not have a decimal point.</p>
<p>ncks -H -d time,5 -d lat,,0. -d lon,330., -d band,.3,.5 -d lev,1000. in.nc out.nc</p>
<p>Assume the domain of the monotonically increasing longitude coordinate <b>lon</b> is 0 &lt; <i>lon</i> &lt; 360. Here, <b>lon</b> is an example of a wrapped coordinate. <b>ncks</b> will extract a hyperslab which crosses the Greenwich meridian simply by specifying the westernmost longitude as <i>min</i> and the easternmost longitude as <i>max</i>, as follows:</p>
<p>ncks -d lon,260.,45. in.nc out.nc</p>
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
