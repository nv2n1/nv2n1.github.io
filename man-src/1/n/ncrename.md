---

title: "ncrename(1)"
name: "ncrename"
section: "1"
letter: "n"
url: "/docs/linux/man/1-ncrename/"
description: "ncrename – netCDF Renamer"
---

<p>ncrename – netCDF Renamer</p> <h2>SYNTAX</h2>
<p>ncrename [-a <i>old_name,new_name</i>] [-a  ... ] [-D] [-d <i>old_name,new_name</i>] [-d  ... ] [-g <i>old_name,new_name</i>] [-g  ... ] [--gaa <i>att_name=</i> <i>att_val</i>]] [--gad <i>att1</i>[,...]] [-H] [-h] [--hdr_pad <i>sz_byt</i>]<i>[--hpss_try]</i> [-l path] [-O] [-p path] [-R] [-r] [--ram_all] [--uio] [-v <i>old_name,new_name</i>] [-v  ... ] <i>input-file</i> [ <i>output-file</i>]</p> <h2>DESCRIPTION</h2>
<p><b>ncrename</b> renames dimensions, variables, and attributes in a netCDF file. Each object that has a name in the list of old names is renamed using the corresponding name in the list of new names. All the new names must be unique. Every old name must exist in the input file, unless the name is preceded by the character <b>.</b>. The validity of the old names is not checked prior to the renaming. Thus, if an old name is specified without the the <b>.</b> prefix and is not present in <i>input-file</i>, <b>ncrename</b> will abort.</p>
<p><b>ncrename</b> is the exception to the normal rules that the user will be interactively prompted before an existing file is changed, and that a temporary copy of an output file is constructed during the operation. If only <i>input-file</i> is specified, then <b>ncrename</b> will change the names of the <i>input-file</i> in place without prompting and without creating a temporary copy of <b>input-file</b>. This is because the renaming operation is considered reversible if the user makes a mistake. The <i>new_name</i> can easily be changed back to <i>old_name</i> by using <b>ncrename</b> one more time.</p>
<p>Note that renaming a dimension to the name of a dependent variable can be used to invert the relationship between an independent coordinate variable and a dependent variable. In this case, the named dependent variable must be one-dimensional and should have no missing values. Such a variable will become a coordinate variable.</p>
<p>According to the netCDF Users Guide, renaming properties in netCDF files does not incur the penalty of recopying the entire file when the <i>new_name</i> is shorter than the <i>old_name</i>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b></dt> 
<dd><i>old_name</i>, <i>new_name</i> Attribute renaming. The old and new names of the attribute are specified by the associated <i>old_name</i> and <i>new_name</i> values. Global attributes are treated no differently than variable attributes. This option may be specified more than once. You cannot change the attribute name for one particular variable (unless it is uniquely named); all occurrences of the attribute of a given name will be renamed. This is considered an oversight and will be addressed in a future version of NCO.</dd> 
<dt><b>-d</b></dt> 
<dd><i>old_name</i>, <i>new_name</i> Dimension renaming. The old and new names of the dimension are specified by the associated <i>old_name</i> and <i>new_name</i> values. This option may be specified more than once.</dd> 
<dt><b>-g</b></dt> 
<dd><i>old_name</i>, <i>new_name</i> Group renaming. The old and new names of the group are specified by the associated <i>old_name</i> and <i>new_name</i> values. This option may be specified more than once.</dd> 
<dt><b>-v</b></dt> 
<dd><i>old_name</i>, <i>new_name</i> Variable renaming. The old and new names of the variable are specified by the associated <i>old_name</i> and <i>new_name</i> values. This option may be specified more than once.</dd> 
<dt><b>-i</b></dt> 
<dd>Interactive. <b>ncrename</b> will prompt for confirmation before overwriting an existing file.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Rename the variable <b>p</b> to <b>pressure</b> and <b>t</b> to <b>temperature</b> in netCDF <b>in.nc</b>. In this case <b>p</b> must exist in the input file (or <b>ncrename</b> will abort), but the presence of <b>t</b> is optional:</p>
<p>ncrename -v p,pressure -v .t,temperature in.nc</p><p><b>ncrename</b> does not automatically attach dimensions to variables of the same name. If you want to rename a coordinate variable so that it remains a coordinate variable, you must separately rename both the dimension and the variable:</p><p>ncrename -d lon,longitude -v lon,longitude in.nc</p>
<p>Create netCDF <b>out.nc</b> identical to <b>in.nc</b> except the attribute <b>_FillValue</b> is changed to <b>missing_value</b> (in all variables which possess it) and the global attribute <b>Zaire</b> is changed to <b>Congo</b>:</p>
<p>ncrename -a _FillValue,missing_value -a Zaire,Congo in.nc out.nc</p>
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
<p><b><a href="/docs/linux/man/1-ncap2/">ncap2</a></b>(1), <b><a href="/docs/linux/man/1-ncatted/">ncatted</a></b>(1), <b><a href="/docs/linux/man/1-ncbo/">ncbo</a></b>(1), <b>ncclimo</b>(1), <b><a href="/docs/linux/man/1-nces/">nces</a></b>(1), <b><a href="/docs/linux/man/1-ncecat/">ncecat</a></b>(1), <b><a href="/docs/linux/man/1-ncflint/">ncflint</a></b>(1), <b>ncz2psx</b>(1), <b>ncz2psx</b>(1), <b><a href="/docs/linux/man/1-ncks/">ncks</a></b>(1), <b><a href="/docs/linux/man/1-nco/">nco</a></b>(1), <b><a href="/docs/linux/man/1-ncpdq/">ncpdq</a></b>(1), <b><a href="/docs/linux/man/1-ncra/">ncra</a></b>(1), <b><a href="/docs/linux/man/1-ncrcat/">ncrcat</a></b>(1), <b>ncremap</b>(1), <b><a href="/docs/linux/man/1-ncrename/">ncrename</a></b>(1), <b><a href="/docs/linux/man/1-ncwa/">ncwa</a></b>(1)</p>
 <h2>HOMEPAGE</h2>
<p>The <b>NCO</b> homepage at &lt;http://nco.sf.net&gt; contains more information.</p>
