---

title: "ncatted(1)"
name: "ncatted"
section: "1"
letter: "n"
url: "/docs/linux/man/1-ncatted/"
description: "ncatted – netCDF Attribute Editor"
---

<p>ncatted – netCDF Attribute Editor</p> <h2>SYNTAX</h2>
<p>ncatted [-a <i>att_dsc</i>] [-a ...] [--bfr <i>sz_byt</i>]<i>[-D</i> <i>dbg_lvl]</i> [--gaa <i>att_name=</i> <i>att_val</i>]] [--gad <i>att1</i>[,...]] [-H] [-h] [--hdr_pad <i>sz_byt</i>] [-l path] [-O] [-p path] [-R] [-r] [--ram_all] [-t] [--uio] <i>input-file</i> [ <i>output-file</i>]</p> <h2>DESCRIPTION</h2>
<p><b>ncatted</b> edits attributes in a netCDF file. If you are editing attributes then you are spending too much time in the world of metadata, and <b>ncatted</b> was written to get you back out as quickly and painlessly as possible. <b>ncatted</b> can <i>append</i>, <i>create</i>, <i>delete</i>, <i>modify</i>, <i>nappend</i>, and <i>overwrite</i> attributes (all explained below). Furthermore, <b>ncatted</b> allows each editing operation to be applied to every variable in a file, thus saving you time when you want to change attribute conventions throughout a file. <b>ncatted</b> interprets character attributes as strings.</p>
<p>Because repeated use of <b>ncatted</b> can considerably increase the size of the <b>history</b> global attribute, the <b>-h</b> switch is provided to override automatically appending the command to the <b>history</b> global attribute in the <i>output-file</i>.</p>
<p>When <b>ncatted</b> is used to change the <b>_FillValue</b> attribute, it changes the associated missing data self-consistently. If the internal floating point representation of a missing value, e.g., 1.0e36, differs between two machines then netCDF files produced on those machines will have incompatible missing values. This allows <b>ncatted</b> to change the missing values in files from different machines to a single value so that the files may then be concatenated together, e.g., by <b>ncrcat</b>, without losing any information.</p>
<p>The key to mastering <b>ncatted</b> is understanding the meaning of the structure describing the attribute modification, <i>att_dsc</i>. Each <i>att_dsc</i> contains five elements, which makes using <b>ncatted</b> somewhat complicated, but powerful. The <i>att_dsc</i> argument structure contains five arguments in the following order:</p>
<p><i>att_dsc</i> = <i>att_nm</i>, <i>var_nm</i>, <i>mode</i>, <i>att_type</i>, <i>att_val</i></p>
<dl> 
<dt><b>att_nm</b></dt> 
<dd>Attribute name. Example: <b>units</b></dd> 
<dt><b>var_nm</b></dt> 
<dd>Variable name. Example: <b>pressure</b></dd> 
<dt><b>mode</b></dt> 
<dd>Edit mode abbreviation. Example: <b>a</b>. See below for complete listing of valid values of <i>mode</i>.</dd> 
<dt><b>att_type</b></dt> 
<dd>Attribute type abbreviation. Example: <b>c</b>. See below for complete listing of valid values of <i>att_type</i>.</dd> 
<dt><b>att_val</b></dt> 
<dd>Attribute value. Example: <b>pascal</b>. There should be no empty space between these five consecutive arguments. The description of these arguments follows in their order of appearance.</dd>
</dl>
<p>The value of <i>att_nm</i> is the name of the attribute you want to edit. This meaning of this should be clear to all users of the <b>ncatted</b> operator.</p>
<p>The value of <i>var_nm</i> is the name of the variable containing the attribute (named <i>att_nm</i>) that you want to edit. There are two very important and useful exceptions to this rule. The value of <i>var_nm</i> can also be used to direct <b>ncatted</b> to edit global attributes, or to repeat the editing operation for every variable in a file. A value of <i>var_nm</i> of global” indicates that <i>att_nm</i> refers to a global attribute, rather than a particular variable's attribute. This is the method <b>ncatted</b> supports for editing global attributes. If <i>var_nm</i> is left blank, on the other hand, then <b>ncatted</b> attempts to perform the editing operation on every variable in the file. This option may be convenient to use if you decide to change the conventions you use for describing the data.</p>
<p>The value of <i>mode</i> is a single character abbreviation ( <b>a</b>, <b>c</b>, <b>d</b>, <b>m</b>, or <b>o</b>) standing for one of five editing modes:</p>
<dl> 
<dt><b>a</b></dt> 
<dd><i>Append</i>. Append value <i>att_val</i> to current <i>var_nm</i> attribute <i>att_nm</i> value <i>att_val</i>, if any. If <i>var_nm</i> does not have an attribute <i>att_nm</i>, it is created with value <i>att_val.</i></dd> 
<dt><b>c</b></dt> 
<dd><i>Create</i>. Create variable <i>var_nm</i> attribute <i>att_nm</i> with <i>att_val</i> if <i>att_nm</i> does not yet exist. If <i>var_nm</i> already has an attribute <i>att_nm</i>, there is no effect.</dd> 
<dt><b>d</b></dt> 
<dd><i>Delete</i>. Delete current <i>var_nm</i> attribute <i>att_nm</i>. If <i>var_nm</i> does not have an attribute <i>att_nm</i>, there is no effect. When <i>Delete</i> mode is selected, the <i>att_type</i> and <i>att_val</i> arguments are superfluous and may be left blank.</dd> 
<dt><b>m</b></dt> 
<dd><i>Modify</i>. Change value of current <i>var_nm</i> attribute <i>att_nm</i> to value <i>att_val</i>. If <i>var_nm</i> does not have an attribute <i>att_nm</i>, there is no effect.</dd> 
<dt><b>n</b></dt> 
<dd><i>Nappend</i>. Append value <i>att_val</i> to current <i>var_nm</i> attribute <i>att_nm</i> value <i>att_val</i>, if any. If <i>var_nm</i> does not have an attribute <i>att_nm</i>, there is no effect.</dd> 
<dt><b>o</b></dt> 
<dd><i>Overwrite</i>. Write attribute <i>att_nm</i> with value <i>att_val</i> to variable <i>var_nm</i>, overwriting existing attribute <i>att_nm</i>, if any. This is the default mode.</dd>
</dl>
<p>The value of <i>att_type</i> is a single character abbreviation ( <b>f</b>, <b>d</b>, <b>l</b>, <b>s</b>, <b>c</b>, or <b>b</b>) standing for one of the six primitive netCDF data types:</p>
<dl> 
<dt><b>f</b></dt> 
<dd><i>Float</i>. Value(s) specified in <i>att_val</i> will be stored as netCDF intrinsic type NC_FLOAT.</dd> 
<dt><b>d</b></dt> 
<dd><i>Double</i>. Value(s) specified in <i>att_val</i> will be stored as netCDF intrinsic type NC_DOUBLE.</dd> 
<dt><b>l</b></dt> 
<dd><i>Long</i>. Value(s) specified in <i>att_val</i> will be stored as netCDF intrinsic type NC_LONG.</dd> 
<dt><b>s</b></dt> 
<dd><i>Short</i>. Value(s) specified in <i>att_val</i> will be stored as netCDF intrinsic type NC_SHORT.</dd> 
<dt><b>c</b></dt> 
<dd><i>Char.</i> Value(s) specified in <i>att_val</i> will be stored as netCDF intrinsic type NC_CHAR.</dd> 
<dt><b>b</b></dt> 
<dd><i>Byte</i>. Value(s) specified in <i>att_val</i> will be stored as netCDF intrinsic type NC_BYTE. The specification of <i>att_type</i> is optional in <i>Delete</i> mode.</dd>
</dl>
<p>The value of <i>att_val</i> is what you want to change attribute <i>att_nm</i> to contain. The specification of <i>att_val</i> is optional in <i>Delete</i> mode. Attribute values for all types besides NC_CHAR must have an attribute length of at least one. Thus <i>att_val</i> may be a single value or one-dimensional array of elements of type <b>att_type</b>. If the <i>att_val</i> is not set or is set to empty space, and the <i>att_type</i> is NC_CHAR, e.g., <b>-a units,T,o,c,&quot;&quot;</b> or <b>-a units,T,o,c,</b>, then the corresponding attribute is set to have zero length. When specifying an array of values, it is safest to enclose <i>att_val</i> in double or single quotes, e.g., <b>-a levels,T,o,s,&quot;1,2,3,4&quot;</b> or <b>-a levels,T,o,s,'1,2,3,4'</b>. The quotes are strictly unnecessary around <i>att_val</i> except when <i>att_val</i> contains characters which would confuse the calling shell, such as spaces, commas, and wildcard characters.</p>
<p>NCO processing of NC_CHAR attributes is a bit like Perl in that it attempts to do what you want by default (but this sometimes causes unexpected results if you want unusual data storage). If the <i>att_type</i> is NC_CHAR then the argument is interpreted as a string and it may contain C-language escape sequences, which NCO will interpret before writing anything to disk. NCO translates valid escape sequences and stores the appropriate ASCII code instead. Since two byte escape sequences represent one byte ASCII codes, e.g., ASCII 10 (decimal), the stored string attribute is one byte shorter than the input string length for each embedded escape sequence. These sequences in particular allow convenient editing of formatted text attributes. See ncks netCDF Kitchen Sink, for more examples of string formatting (with the <b>ncks</b> <b>-s</b> option) with special characters.</p>
<p>Analogous to <b>printf</b>, other special characters are also allowed by <b>ncatted</b> if they are &quot;protected&quot; by a backslash. NCO simply strips away the leading backslash from these characters before editing the attribute. No other characters require protection by a backslash. Backslashes which precede any other character will not be filtered and will be included in the attribute.</p>
<p>Note that the NUL character which terminates C language strings is assumed and need not be explicitly specified. If NUL is input, it will not be translated (because it would terminate the string in an additional location). Because of these context-sensitive rules, if wish to use an attribute of type NC_CHAR to store data, rather than text strings, you should use <b>ncatted</b> with care.</p> <h2>EXAMPLES</h2>
<p>Append the string &quot;Data version 2.0.\n&quot; to the global attribute <b>history</b>:</p>
<p>ncatted -O -a history,global,a,c,&quot;Data version 2.0\n&quot; in.nc</p><p>Note the use of embedded C language <b>printf()</b>-style escape sequences.</p><p>Change the value of the <b>long_name</b> attribute for variable <b>T</b> from whatever it currently is to &quot;temperature&quot;:</p>
<p>ncatted -O -a long_name,T,o,c,temperature in.nc</p>
<p>Delete all existing <b>units</b> attributes:</p>
<p>ncatted -O -a units,,d,, in.nc</p><p>The value of <i>var_nm</i> was left blank in order to select all variables in the file. The values of <i>att_type</i> and <i>att_val</i> were left blank because they are superfluous in <i>Delete</i> mode.</p><p>Modify all existing <b>units</b> attributes to &quot;meter second-1&quot;</p>
<p>ncatted -O -a units,,m,c,&quot;meter second-1&quot; in.nc</p>
<p>Overwrite the <b>quanta</b> attribute of variable <b>energy</b> to an array of four integers.</p>
<p>ncatted -O -a quanta,energy,o,s,&quot;010,101,111,121&quot; in.nc</p>
<p>See the manual for more complex examples, including how to input C-language escape sequences and other special characters like backslashes and question marks.</p>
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
