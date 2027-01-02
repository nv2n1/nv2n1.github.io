---
title: "mincinfo(1)"
name: "mincinfo"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mincinfo/"
description: "mincinfo – print out specified information about a minc file"
---

<p>mincinfo – print out specified information about a minc file</p>
 <h2>SYNOPSIS</h2>
<pre><code>mincinfo [&lt;options&gt;] &lt;file&gt; [&lt;file&gt; ...]</code></pre><h2>DESCRIPTION</h2>
<p><i>mincinfo</i> will print out either a general description of a minc file (type, sign and range of data, plus a brief description of dimensions and their order), or specific information about dimensions, variables or attributes in the file. This program can be very useful for building shell scripts that access minc files.</p>
<p>All information given by <i>mincinfo</i> is presented as read from the file with no transformation. This means that start and step values, for example, are not in the world coordinate system. To display the start values for a file in world coordinates, use <i>voxeltoworld</i>.</p>
 <h2>OPTIONS</h2>
<p>Note that options can be specified in abbreviated form (as long as they are unique) and can be given anywhere on the command line. Dimensions, variables and attributes are all specified by name. Attributes are specified by <i>variable:attribute</i> where <i>variable</i> can be omitted to specify global attributes. More than one option can be specified, in which case the return value from each option is printed on a separate line (<b>-image_info</b> prints on many lines) in the order of the options on the command line.</p>

<dl> 
<dt><b>-image_info</b></dt> 
<dd>Print out the default general information about the file. This information includes the type, sign and range of the pixel data, the order of the dimensions, and a list of dimensions giving name, length, start and step for each one.</dd> 
<dt><b>-dimnames</b></dt> 
<dd>Print out a space-separated list of the dimensions in the file.</dd> 
<dt><b>-varnames</b></dt> 
<dd>Print out a space-separated list of the variables in the file.</dd> 
<dt><b>-dimlength</b> <i>dimension</i></dt> 
<dd>Print the length of the specified dimension.</dd> 
<dt><b>-vartype</b> <i>variable</i></dt> 
<dd>Print the type of the variable.</dd> 
<dt><b>-vardims</b> <i>variable</i></dt> 
<dd>Print a space-separated list of the dimensions that subscript the variable (in C order).</dd> 
<dt><b>-varatts</b> <i>variable</i></dt> 
<dd>Print a space-separated list of the attribute names for the specified variable.</dd> 
<dt><b>-varvalues</b> <i>variable</i></dt> 
<dd>Print a newline-separated list of the values of the specified variable.</dd> 
<dt><b>-atttype</b> <i>variable:attribute</i></dt> 
<dd>Print out the type of the specified attribute.</dd> 
<dt><b>-attvalue</b> <i>variable:attribute</i></dt> 
<dd>Print out a space-separated list of the values of the specified attribute.</dd> 
<dt><b>-error_string</b> <i>string</i></dt> 
<dd>Specifies a string to print out if an error occurs. This will cause the program to exit with normal status. The default is to print an appropriate error message and exit with an error status.</dd> 
<dt><b>-help</b></dt> 
<dd>Print summary of command-line options and abort.</dd> 
<dt><b>-version</b></dt> 
<dd>Print the program's version number and exit.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>Print out standard information about a minc file.</p>
<dl> 
 
<dd>mincinfo file.mnc</dd>
</dl>
<p>Print out contents of global history attribute.</p>
<dl> 
 
<dd>mincinfo file.mnc -attvalue :history</dd>
</dl>
<p>Print out step value for x dimension, setting the default value to 1.</p>
<dl> 
 
<dd>mincinfo file.mnc -attvalue xspace:step -error 1</dd>
</dl>
<p>Print out the step values for x, y and z, setting the default value to 1.</p>
<dl> 
 
<dd>mincinfo file.mnc -error 1 \ <br/> -attvalue xspace:step \ <br/> -attvalue yspace:step \ <br/> -attvalue zspace:step</dd>
</dl>
<p>Print out the names of the dimensions subscripting the image variable.</p>
<dl> 
 
<dd>mincinfo file.mnc -vardims image  </dd>
</dl> <h2>AUTHOR</h2>
<p>Peter Neelin</p>
 <h2>COPYRIGHTS</h2>
<p>Copyright © 1993 by Peter Neelin</p>
 <h2>SEE ALSO</h2>
<p><b>voxeltoworld</b>(1)</p>
