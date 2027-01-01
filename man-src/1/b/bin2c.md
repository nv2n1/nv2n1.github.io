---
title: "bin2c(1)"
name: "bin2c"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bin2c/"
description: "bin2c – embed data files into C as variables"
---

<p>bin2c – embed data files into C as variables</p> <h2>Syntax</h2>
<p><b>bin2c</b> [<b>-C</b> <i>program-file</i>] [<b>-D</b> <i>dir_prefix</i>] [<b>-H</b> <i>header-file</i>] [<b>-G</b> <i>guard-name</i>] [<b>-p</b> <i>num</i>] [<b>-v</b>] [<b>--ultra</b>] [<b>--wxbitmap</b>] <i>file</i>...</p> <h2>Description</h2>
<p>bin2c converts files to C variables. It does so by reading the contents of each file supplied on the argument line and writes out C program code that defines a variable with the file's contents.</p>
<p>hxtools's bin2c implementation supports:</p>
<ul> <li>space-efficient encoding of the arbitrary data</li> <li>multiple input files</li> <li>creation of either a standalone .h file, or a .c/.h file pair. (See examples below.)</li>
</ul> <h2>Options</h2>
<dl> 
<dt><b>-C</b> <i>file</i></dt> 
<dd>If specified, causes the variable <b>definition</b> to be emitted to the given filename.</dd> 
<dt><b>-D</b> <i>dir_prefix</i></dt> 
<dd>All filenames on the command line will be prefixed with the given directory. This has the implication that files will be searched relative to <i>dir_prefix</i>, while the variable name ending up in the C source for an image will remain non-prefixed.</dd> 
<dt><b>-G</b> <i>name</i></dt> 
<dd>Request that an include guard by the identifier <i>guard-name</i> is emitted into the header file. If -C was specified and a .c/.h pair is generated, an include guard is always emitted, and the -G option can be used to set that name.</dd> 
<dt><b>-H</b> <i>file</i></dt> 
<dd>The file where the variable <b>declarations</b> will be emitted to. If <b>-C</b> was not specified, <i>h-file</i> will not contain any header guard by default, and it will contain the variable definition, the latter of which will be marked as <b>static</b> (file scope).</dd> 
<dt><b>-p</b> <i>num</i></dt> 
<dd>Strip <i>num</i> leading path components when transforming input paths to variable names. If <i>num</i> is negative, that many trailing path components are <b>retained</b>. If <b>-p</b> is not specified, the default is -1.</dd> 
<dt><b>-v</b></dt> 
<dd>Be verbose. Show all the names and filenames that bin2c will write.</dd> 
<dt><b>--ultra</b></dt> 
<dd>Writeout the raw data as a string literal. As the literal contains a trailing NUL byte, the size of the array is necessarily also one byte longer than the raw data, which you need to account for. (In C, it would be possible to write char x[3] = &quot;ABC&quot;, but this leads to an error in C++ where x[4] is required.)</dd> 
<dt><b>--wxbitmap</b></dt> 
<dd>Generate C++ code that generates wxBitmap objects. (Implies Ultra encoding, and deals with it appropriately, too.)</dd>
</dl> <h2>Examples</h2>
<p>To generate a single C header file that behaves like XPM files and which is suitable for inclusion into a C program file of your own:</p>
<p>bin2c -H images.h foo.png bar.png</p>
<p>To generate a .c/.h pair instead, the invocation is:</p>
<p>bin2c -C images.c foo.png bar.png</p>
<p>This will create a C program file &quot;images.c&quot; containing all the definitions and a &quot;images.h&quot; that your code can use to get ahold of the declarations.</p> <h2>History</h2>
<p>hxtools's bin2c developed from the earlier png2wx.pl utility.</p> <h2>See also</h2>
<p><b>hxtools</b>(7)</p>
