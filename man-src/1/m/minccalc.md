---
title: "minccalc(1)"
name: "minccalc"
section: "1"
letter: "m"
url: "/docs/linux/man/1-minccalc/"
description: "minccalc – perform complex math operations on minc files"
---

<p>minccalc – perform complex math operations on minc files</p>
 <h2>SYNOPSIS</h2>
<pre><code>mincalc [&lt;options&gt;] &lt;in1&gt;.mnc [&lt;in2&gt;.mnc...] &lt;out&gt;.mnc</code></pre><h2>DESCRIPTION</h2>
<p><i>Minccalc</i> will perform complex, voxel-by-voxel math operations, on one or more minc files of the same shape and having the same coordinate sampling, producing a single output file. The operations to be performed are input using the <b>-expression</b> argument (see <b>EXPRESSIONS</b>). By default, the output file is the last non-option argument. However, if the <b>-outfile</b> option is used, then all non-option arguments are considered input files and the output file names come from the <b>-outfile</b> options, of which there can be more than one.</p>
 <h2>OPTIONS</h2>
<p>Note that options can be specified in abbreviated form (as long as they are unique) and can be given anywhere on the command line.</p>
<dl> 
<dt><b>-2</b></dt> 
<dd>Create MINC 2.0 format output files.</dd> 
<dt><b>-help</b></dt> 
<dd>Print summary of command-line options and exit.</dd> 
<dt><b>-version</b></dt> 
<dd>Print the program's version number and exit.</dd> 
<dt><b>-clobber</b></dt> 
<dd>Overwrite an existing file.</dd> 
<dt><b>-noclobber</b></dt> 
<dd>Don't overwrite an existing file (default).</dd> 
<dt><b>-no_clobber</b></dt> 
<dd>Synonym for -noclobber.</dd> 
<dt><b>-verbose</b></dt> 
<dd>Print out progress information for each chunk of data copied (default).</dd> 
<dt><b>-quiet</b></dt> 
<dd>Do not print out progress information.</dd> 
<dt><b>-debug</b></dt> 
<dd>Print out debugging information.</dd> 
<dt><b>-copy_header</b></dt> 
<dd>Copy all of the header information from the first input file (default for one input file).</dd> 
<dt><b>-nocopy_header</b></dt> 
<dd>Do not copy all of the header from the first input file; copy only coordinate information (default for more than one input file).</dd> 
<dt><b>-filetype</b></dt> 
<dd>Create an output file with the same type as the first input file (default).</dd> 
<dt><b>-byte</b></dt> 
<dd>Store output voxels in 8-bit integer format.</dd> 
<dt><b>-short</b></dt> 
<dd>Store output voxels in 16-bit integer format.</dd> 
<dt><b>-int</b></dt> 
<dd>Store output voxels in 32-bit integer format.</dd> 
<dt><b>-long</b></dt> 
<dd>Superseded by <b>-int</b>.</dd> 
<dt><b>-float</b></dt> 
<dd>Store output voxels in 32-bit floating point format.</dd> 
<dt><b>-double</b></dt> 
<dd>Store output voxels in 64-bit floating point format.</dd> 
<dt><b>-signed</b></dt> 
<dd>Use signed, two's complement integer format. Applies only if the output voxel type is specified to be an integer type (one of <b>-byte</b>, <b>-short</b>, <b>-int</b> or <b>-long</b>).</dd> 
<dt><b>-unsigned</b></dt> 
<dd>Use unsigned integer format. Applies only if the output voxel type is specified to be an integer type (one of <b>-byte</b>, <b>-short</b>, <b>-int</b> or <b>-long</b>).</dd> 
<dt><b>-range</b> <i>min max</i></dt> 
<dd>Restrict the valid range of integer data. Applies only if one of the <b>-byte</b>, <b>-short</b>, <b>-int</b> or <b>-long</b> options is specified.</dd> 
<dt><b>-max_buffer_size_in_kb</b> <i>size</i></dt> 
<dd>Specify the maximum size of the internal buffers (in kbytes). Default is 4096 (4MB).</dd> 
<dt><b>-dimension</b> <i>dimname</i></dt> 
<dd>Specify a dimension along which we wish to perform a cumulative operation.</dd> 
<dt><b>-check_dimensions</b></dt> 
<dd>Check that all input files have matching sampling in world dimensions (default).</dd> 
<dt><b>-nocheck_dimensions</b></dt> 
<dd>Ignore any differences in world dimensions sampling for input files.</dd> 
<dt><b>-propagate_nan</b></dt> 
<dd>For cumulative vector operations (<b>sum</b>, <b>prod</b> and <b>avg</b>), invalid data (Not-A-Number or NaN) in any element of the vector will produce invalid data in the result (default).</dd> 
<dt><b>-ignore_nan</b></dt> 
<dd>For cumulative vector operations, invalid data (NaN) in the vector is ignored, ie. treated as though it is not present.</dd> 
<dt><b>-nan</b></dt> 
<dd>When an illegal operation is attempted at a voxel (such as divide by zero), the result is invalid data (NaN) (default). Having no valid input data for a cumulative operation is also considered an illegal operation when <b>-ignore_nan</b> is used.</dd> 
<dt><b>-zero</b></dt> 
<dd>When an illegal operation is attempted at a voxel (such as divide by zero), the result is value zero.</dd> 
<dt><b>-illegal_value</b> <i>value</i></dt> 
<dd>When an illegal operation is attempted at a voxel (such as divide by zero), the result is the value specified by this option.</dd> 
<dt><b>-expression</b> <i>string</i></dt> 
<dd>Specify the expression to evaluate at each voxel (see EXPRESSIONS).</dd> 
<dt><b>-expfile</b> <i>filename</i></dt> 
<dd>Specify a file containing an expression to evaluate at each voxel (see EXPRESSIONS). If filename ``-'' is given, then the expression is read from stdin. The only difference from command-line expressions is that comments can be given in the file. A comment line is specified by placing a ``#'' as the first non-whitespace character of the line. Minccalc scripts can be created by setting the first line to <p> <br/> #! /usr/local/mni/bin/minccalc -expfile</p>  </dd> 
<dt><b>-outfile</b> <i>symbol output-file</i></dt> 
<dd>Specify that output should be written to the specified file, taking values from the symbol which should be created in the expression (see the <b>EXAMPLES</b> section). If this option is given, then all non-option arguments are taken as input files. This option can be used multiple times for multiple output files.</dd> 
<dt><b>-eval_width</b> <i>value</i></dt> 
<dd>Specify the number of voxels to process in parallel. Default is 200.  </dd>
</dl> <h2>EXPRESSIONS</h2>
<p>The <b>-expression</b> argument is a single string that describes the function to evaluate. The function expression is typically written in terms of the vector A.</p>
<p>For example, the following expression will sum the first two input files together:</p>
<p> <br/> A[0] + A[1]</p>
<p>Multiple expressions can be given separated by semicolons, in which case only the value of the last expression is used. These expression lists can be used with assignment expressions to make the syntax very C-like:</p>
<p> <br/> ratio = A[0]/A[1]; A[2]*exp(-ratio)</p>
<p>An expression list in curly brackets is a valid expression and returns the value of last expression in the list. This is particularly useful in <b>for</b> and <b>if</b> expressions (see below).</p>
<p>There are two types of values in the language: vectors and scalars. Scalars literals are floating point numbers or may appear as symbols whose name starts with a lowercase letter.</p>
<p>Besides normal scalar operators such as +, -, * and /, the expression language also supports the infix exponentiation operator ^ , the usual relational operators &lt;, &lt;=, &gt;, &gt;=, ==, != as well as the boolean operators &amp;&amp; (and), || (or) and ! (not). Note that the &amp;&amp; and || boolean operators always evaluate both operands, unlike C. Scalar mathematical functions include <b>abs</b>, <b>sqrt</b>, <b>exp</b>, <b>log</b>, <b>sin</b>, <b>cos</b>, <b>tan</b>, <b>asin</b>, <b>acos</b> and <b>atan</b>. There are also some specialized functions:</p>
<p> <br/> isnan(v) - 1 if v is invalid and 0 otherwise <br/> clamp(v1,v2,v3) - v1 bounded by [v2, v3] <br/> segment(v1,v2,v3) - tests if v1 is in [v2, v3]</p>
<p>The scalar constant NaN is defined such that isnan(NaN) return 1.</p>
<p>Vectors can be written in the following `extensional' form</p>
<p> <br/> [ value1, value2, ... ]</p>
<p>or by using the following range-generating notations:</p>
<p> <br/> [ a : b ] generates {a, a+1, ..., b-1, b} <br/> [ a : b ) generates {a, a+1, ..., b-1} <br/> ( a : b ] generates {a+1, ..., b-1, b} <br/> ( a : b ) generates {a+1, ..., b-1}</p>
<p>or be generated, by `intension'. The following intension expression generates the vector {3,2,1}:</p>
<p> <br/> { i in [1:3] | 4 - i }</p>
<p>Vectors may also appear as symbols whose name starts with an uppercase letter.</p>
<p>In addition to the scalar operators, the following vector operators are supplied:</p>
<p> <br/> avg - the average value of the scalars in vector <br/> len - the length of <br/> sum - the sum of the elements of <br/> prod - the product of the elements of <br/> max - the maximum value of <br/> min - the minimum value of <br/> imax - the index of the maximum value of <br/> imin - the index of the minimum value of <br/> V[s] - the s'th element of vector V with origin 0.</p>
<p>Symbol names are introduced into a global symbol table by assignment expressions of the form</p>
<p> <br/> a = A[2] * log(2)</p>
<p>Symbols starting with a lowercase letter represent scalars while those starting with an uppercase letter represent vectors. Since = is an operator, its result can be used in an expression (as in C).</p>
<p>A few control constructs are provided:</p>
<p>For loops can be created to loop over a vector, assigning each value to a symbol and then evaluating an expression. This is done with expressions of the form</p>
<p> <br/> total=0; for{i in [0:len(A))} total=total+A[i]; total</p>
<p>which is equivalent to sum(A). Note that this is similar to using</p>
<p> <br/> total=0; len{i in [0:len(A)) | total=total+A[i]}; total</p>
<p>since the <b>for</b> construct is actually an operator (although it is usually only used for changing symbol values). Note also that without the final &quot;total&quot;, the expression would not be very useful since it would only return the length of the vector.</p>
<p>As in C, a list of expressions can be specified in curlies:</p>
<p> <br/> total=total2 = 0; <br/> for {i in [0:len(A))} { <br/> total = total + A[i]; <br/> total2 = total2 + A[i]^2 <br/> }</p>
<p>There are also a few forms of the <b>if-then-else</b> construct:</p>
<p> <br/> A[0]&lt;0 ? 0 : A[0]</p>
<p> <br/> if (A[0]&lt;0) result=0 else result=A[0]</p>
<p>The <b>else</b> is optional. Again, the if construct is an operator, and the <b>then</b> or <b>else</b> expressions can be expression lists in curlies, in which case the value of the last expression is returned. If the <b>else</b> expression is missing, then the value 0 is returned when the test expression is 0 (false).</p>
<p>The principal oddity with the <b>for</b> and <b>if</b> constructs is that unlike C statements, they must be separated from the next expression by a semicolon even when an expression list in curlies is used:</p>
<p> <br/> for i in [0:len(A)) {total=total+A[i]} ; total/len(A) <br/> if (A[i]&gt;0) {result=2;} else {result=1} ; result*5</p>
<p>An alternative way to introduce symbol names is through <b>let</b>-expressions. For example, the following expression will always evaluate to 3:</p>
<p> <br/> let a = 1, b = 2 in a + b</p>
<p>These were originally designed to create variables only within the evaluated expression, but modifications have been made so that the global symbol table is changed.</p>
 <h2>EXAMPLES</h2>
<p>Here is an expression for calculating standard deviation, taking into account the possibility of invalid input data, which is ignored:</p>
<p> <br/> s0 = s1 = s2 = 0;</p>
<p> <br/> for { i in [0:len(A)) } { <br/> v=A[i]; <br/> if (!isnan(v)) { <br/> s0 = s0 + 1; <br/> s1 = s1 + v; <br/> s2 = s2 + v*v; <br/> } <br/> };</p>
<p> <br/> if (s0 &gt; 1) { <br/> sqrt((s2 - s1*s1/s0) / (s0-1)); <br/> } <br/> else { <br/> NaN; <br/> };</p>
<p>The last if could be changed to return 0 if s0 is &gt; 0 but &lt;= 1. We also drop the curly brackets, but then there must not be a &quot;;&quot; between the if and the else</p>
<p> <br/> if (s0 &gt; 1) <br/> sqrt((s2 - s1*s1/s0) / (s0-1)) <br/> else if (s0 &gt; 0) <br/> 0 <br/> else <br/> NaN</p>
<p>If we want both the mean and the standard deviation, we can use the <b>-outfile</b> option, invoking the command with</p>
<p> <br/> minccalc -expfile stdev \ <br/> -outfile mean mean.mnc \ <br/> -outfile stdev stdev.mnc \ <br/> infile1.mnc infile2.mnc ...</p>
<p>And using the expression file (with yet another form of if expression):</p>
<p> <br/> s0 = s1 = s2 = 0;</p>
<p> <br/> for {i in [0:len(A))} { <br/> v=A[i]; <br/> if (!isnan(v)) { <br/> s0 = s0 + 1; <br/> s1 = s1 + v; <br/> s2 = s2 + v*v; <br/> } <br/> };</p>
<p> <br/> stdev = (s0 &gt; 1) ? sqrt((s2 - s1*s1/s0) / (s0-1)) : <br/> (s0 &gt; 0) ? 0 : NaN ; <br/> mean = (s0 &gt; 0) ? s1 / s0 : NaN ;</p>

 <h2>CAVEATS</h2>
<p>A few things you should remember...</p>
<p>Vector variables must start with an uppercase letter.</p>
<p>Vector variable names must not be one of the function keywords, <br/> sum, len, prod, ... etc</p>
<p>For loops and if expressions always need to be separated from the next expression by a semicolon.</p>
<p>The symbol table is global.</p>
<p>Boolean operators &amp;&amp; and || always evaluate both operands.</p>
<p>A note on parallelism: For efficiency reasons, evaluations are done on many voxels at once (the number of voxels is referred to as the width of the evaluation and is changed with the <b>-eval_width</b> option). An odd consequence of this is that both sides of an if-else statement are always evaluated (unless all voxels give the same test result), but statements within each consequent are only evaluated on the appropriate voxels. In particular, entries in the symbol table are only modified according to a voxel mask. A side-effect of this is that any vector symbol set in an if-else consequent must not change the length of the symbol (although it can create it) and both sides of the consequent must agree on the length of any vector symbols that they both modify. If this is not clear, just try it - the program will complain if it is not happy.</p>
 <h2>AUTHOR</h2>
<p>Andrew Janke - a.janke@gmail.com</p>
 <h2>COPYRIGHTS</h2>
<p>Copyright © 2000 by Andrew Janke</p>
 <h2>SEE ALSO</h2>
<p><b>mincmath</b>(1)</p>
