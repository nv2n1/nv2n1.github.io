---
title: "mincgen(1)"
name: "mincgen"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mincgen/"
description: "mincgen – Generate a MINC file from a CDL file."
---

<p>mincgen – Generate a MINC file from a CDL file.</p> <h2>SYNOPSIS</h2>
<pre><code>mincgen [-b] [-n] [-o minc_filename] input_file</code></pre><h2>DESCRIPTION</h2>
<p><b>mincgen</b> generates a MINC file. The input to <b>mincgen</b> is a description of a MINC file in a small language known as CDL (network Common Data form Language), described below. If no options are specified in invoking <b>mincgen</b>, it merely checks the syntax of the input CDL file, producing error messages for any violations of CDL syntax. Other options can be used to create the corresponding MINC file.</p>
<p><b>mincgen</b> may be used with the companion program <b>mincdump</b> to perform some simple operations on MINC files. For example, to rename a dimension in a MINC file, use <b>mincdump</b> to get a CDL version of the MINC file, edit the CDL file to change the name of the dimensions, and use <b>mincgen</b> to generate the corresponding MINC file from the edited CDL file.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-b</b></dt> 
<dd>Create a (binary) MINC file. If the <b>-o</b> option is absent, a default file name will be constructed from the MINC name (specified after the <b>netcdf</b> or <b>hdf5</b> keyword in the input) by appending the `.mnc' extension. If a file already exists with the specified name, it will be overwritten.</dd> 
<dt><b>-o</b> minc_filename</dt> 
<dd>Name for the binary MINC file created. If this option is specified, it implies the &quot;<b>-b</b>&quot; option. (This option is necessary because MINC files cannot be written directly to standard output, since standard output is not seekable.)</dd>
</dl> <h2>EXAMPLES</h2>
<p>Check the syntax of the CDL file `<b>foo.cdl</b>':</p> <p>mincgen foo.cdl</p> <p>From the CDL file `<b>foo.cdl</b>', generate an equivalent binary MINC file named `<b>x.mnc</b>':</p> <p>mincgen -o x.mnc foo.cdl</p> <h2>USAGE</h2> <h3>CDL Syntax Summary</h3>
<p>Below is an example of CDL syntax, describing a MINC file with several named dimensions (xspace, yspace, and zspace), variables (zspace, image), variable attributes (valid_range, signtype), and some data. CDL keywords are in boldface. (This example is intended to illustrate the syntax; a real CDL file would have a more complete set of attributes so that the data would be more completely self-describing.)</p>
 <pre><b>netcdf</b> foo {  // an example MINC specification in CDL
<b>dimensions</b>:
	xspace = 8;
        yspace = 8;
        zspace = 5;
<b>variables</b>:
	<b>float</b>  xspace;
        <b>float</b>  yspace;
	<b>float</b>  zspace(zspace);
	<b>short</b>  image(zspace,yspace,xspace);
        <b>double</b> image-min(zspace)
        <b>double</b> image-max(zspace)
	// variable attributes
        image:valid_range = 0,5;
<b>data</b>:
        image-min = -1,-1,-1,-1,-1;
        image-max = 1,1,1,1,1;
        image = 
        0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,
        0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,
        1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,
        1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,
        2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,
        2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,
        3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,
        3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,
        5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,
        5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5;
        zspace = 0,2,3.5,7,10;
}</pre> <p>All CDL statements are terminated by a semicolon. Spaces, tabs, and newlines can be used freely for readability. Comments may follow the characters `//' on any line.</p>
<p>A CDL description consists of three optional parts: <i>dimensions</i>, <i>variables</i>, and <i>data</i>, beginning with the keyword <b>dimensions:</b>, <b>variables:</b>, and <b>data</b>, respectively. The variable part may contain <i>variable</i> <i>declarations</i> and <i>attribute assignments</i>.</p>
<p>A MINC <i>dimension</i> is used to define the shape of one or more of the multidimensional variables contained in the MINC file. A MINC dimension has a name, a size, and possibly several other attributes.</p>
<p>A <i>variable</i> represents a multidimensional array of values of the same type. A variable has a name, a data type, and a shape described by its list of dimensions. Each variable may also have associated <i>attributes</i> (see below) as well as data values. The name, data type, and shape of a variable are specified by its declaration in the <i>variable</i> section of a CDL description. A variable may have the same name as a dimension; by convention such a variable is one-dimensional and contains coordinates of the dimension it names. Dimensions need not have corresponding variables.</p>
<p>A netCDF <i>attribute</i> contains information about a netCDF variable or about the whole netCDF dataset. Attributes are used to specify such properties as units, special values, maximum and minimum valid values, scaling factors, offsets, and parameters. Attribute information is represented by single values or arrays of values. For example, &quot;units&quot; is an attribute represented by a character array such as &quot;celsius&quot;. An attribute has an associated variable, a name, a data type, a length, and a value. In contrast to variables that are intended for data, attributes are intended for metadata (data about data).</p>
<p>In CDL, an attribute is designated by a variable and attribute name, separated by `:'. It is possible to assign <i>global</i> attributes not associated with any variable to the file as a whole by using `:' before the attribute name. The data type of an attribute in CDL is derived from the type of the value assigned to it. The length of an attribute is the number of data values assigned to it, or the number of characters in the character string assigned to it. Multiple values are assigned to non-character attributes by separating the values with commas. All values assigned to an attribute must be of the same type.</p>
<p>The names for CDL dimensions, variables, and attributes must begin with an alphabetic character or `_', and subsequent characters may be alphanumeric or `_' or `-'.</p>
<p>The optional <i>data</i> section of a CDL specification is where variables may be initialized. The syntax of an initialization is simple: a variable name, an equals sign, and a comma-delimited list of constants (possibly separated by spaces, tabs and newlines) terminated with a semicolon. For multi-dimensional arrays, the last dimension varies fastest. Thus row-order rather than column order is used for matrices. If fewer values are supplied than are needed to fill a variable, it is extended with a type-dependent `fill value', which can be overridden by supplying a value for a distinguished variable attribute named `NC_FillValue'. The types of constants need not match the type declared for a variable; coercions are done to convert integers to floating point, for example. The constant `_' can be used to designate the fill value for a variable.</p> <h3>Primitive Data Types</h3> <pre><b>char</b>	characters
<b>byte</b>	8-bit data
<b>short</b>	16-bit signed integers
<b>long</b>	32-bit signed integers
<b>int</b>	(synonymous with <b>long</b>)
<b>float</b>	IEEE single precision floating point (32 bits)
<b>real</b>	(synonymous with <b>float</b>)
<b>double</b>	IEEE double precision floating point (64 bits)</pre> <p>Except for the added data-type <b>byte</b> and the lack of <b>unsigned</b>, CDL supports the same primitive data types as C. The names for the primitive data types are reserved words in CDL, so the names of variables, dimensions, and attributes must not be type names. In declarations, type names may be specified in either upper or lower case.</p>
<p>Bytes differ from characters in that they are intended to hold a full eight bits of data, and the zero byte has no special significance, as it does for character data.</p>
<p>Shorts can hold values between -32768 and 32767.</p>
<p>Longs can hold values between -2147483648 and 2147483647. <b>int</b> and <b>integer</b> are accepted as synonyms for <b>long</b> in CDL declarations. Now that there are platforms with 64-bit representations for C longs, it may be better to use the <b>int</b> synonym to avoid confusion.</p>
<p>Floats can hold values between about -3.4+38 and 3.4+38. Their external representation is as 32-bit IEEE normalized single-precision floating point numbers. <b>real</b> is accepted as a synonym for <b>float</b> in CDL declarations.</p>
<p>Doubles can hold values between about -1.7+308 and 1.7+308. Their external representation is as 64-bit IEEE standard normalized double-precision floating point numbers.</p> <h3>CDL Constants</h3>
<p>Constants assigned to attributes or variables may be of any of the basic MINC types. The syntax for constants is similar to C syntax, except that type suffixes must be appended to shorts and floats to distinguish them from longs and doubles.</p>
<p>A <i>byte</i> constant is represented by a single character or multiple character escape sequence enclosed in single quotes. For example,</p> <pre> 'a'		// ASCII `a'
 '\0'		// a zero byte
 '\n'		// ASCII newline character
 '\33'		// ASCII escape character (33 octal)
 '\x2b'	// ASCII plus (2b hex)
 '\377'	// 377 octal = 255 decimal, non-ASCII</pre> <p>Character constants are enclosed in double quotes. A character array may be represented as a string enclosed in double quotes. The usual C string escape conventions are honored. For example</p> <pre>&quot;a&quot;		// ASCII `a'
&quot;Two\nlines\n&quot;	// a 10-character string with two embedded newlines
&quot;a bell:\007&quot;	// a string containing an ASCII bell</pre><p>Note that the character array &quot;a&quot; would fit in a one-element variable, since no terminating NULL character is assumed. However, a zero byte in a character array is interpreted as the end of the significant characters by the <b>mincdump</b> program, following the C convention. Therefore, a NULL byte should not be embedded in a character string unless at the end: use the <i>byte</i> data type instead for byte arrays that contain the zero byte. MINC and CDL have no string type, but only fixed-length character arrays, which may be multi-dimensional.</p><p><i>short</i> integer constants are intended for representing 16-bit signed quantities. The form of a <i>short</i> constant is an integer constant with an `s' or `S' appended. If a <i>short</i> constant begins with `0', it is interpreted as octal, except that if it begins with `0x', it is interpreted as a hexadecimal constant. For example:</p> <pre>-2s	// a short -2
0123s	// octal
0x7ffs  //hexadecimal</pre> <p><i>Long</i> integer constants are intended for representing 32-bit signed quantities. The form of a <i>long</i> constant is an ordinary integer constant, although it is acceptable to append an optional `l' or `L'. If a <i>long</i> constant begins with `0', it is interpreted as octal, except that if it begins with `0x', it is interpreted as a hexadecimal constant. Examples of valid <i>long</i> constants include:</p> <pre>-2
1234567890L
0123		// octal
0x7ff		// hexadecimal</pre> <p>Floating point constants of type <i>float</i> are appropriate for representing floating point data with about seven significant digits of precision. The form of a <i>float</i> constant is the same as a C floating point constant with an `f' or `F' appended. For example the following are all acceptable <i>float</i> constants:</p> <pre>-2.0f
3.14159265358979f	// will be truncated to less precision
1.f</pre> <p>Floating point constants of type <i>double</i> are appropriate for representing floating point data with about sixteen significant digits of precision. The form of a <i>double</i> constant is the same as a C floating point constant. An optional `d' or `D' may be appended. For example the following are all acceptable <i>double</i> constants:</p> <pre>-2.0
3.141592653589793
1.0e-20
1.d</pre>  <h2>AUTHOR</h2>
<p>Originally written by members of the Unidata Program at the University Corporation for Atmospheric Research.</p>
<p>Modified by Bert Vincent (bert@bic.mni.mcgill.ca) for use with both netCDF and HDF5 files.</p>
 <h2>COPYRIGHTS</h2>
<p>Copyright © University Corporation for Atmospheric Research</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ncdump/">ncdump</a></b>(1), <b><a href="/docs/linux/man/1-ncgen/">ncgen</a></b>(1), <b><a href="/docs/linux/man/3-netcdf/">netcdf</a></b>(3)</p> <h2>BUGS</h2>
<p>The CDL syntax makes it easy to assign what looks like an array of variable-length strings to a variable, but the strings will simply be concatenated into a single array of characters, since MINC cannot represent an array of variable-length strings in one MINC variable.</p>
<p>MINC and CDL do not yet support a type corresponding to a 64-bit integer.</p>
