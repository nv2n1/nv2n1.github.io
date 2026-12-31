---

title: "slice2cpp(1)"
name: "slice2cpp"
section: "1"
letter: "s"
url: "/docs/linux/man/1-slice2cpp/"
description: "slice2cpp – The Slice to C++ compiler."
---

<p>slice2cpp – The Slice to C++ compiler.</p>
 <h2>SYNOPSIS</h2>
<pre><code>slice2cpp [options] [files]</code></pre><h2>DESCRIPTION</h2>
<p>slice2cpp compiles Slice files to C++. The macro __SLICE2CPP__ is defined during this compilation.</p>
<p>Full documentation for slice2cpp is available online at: <br/> https://docs.zeroc.com/ice/3.8/cpp/using-the-slice-compilers</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Displays help message.  </dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Displays the compiler version.  </dd> 
<dt><b>-DNAME</b></dt> 
<dd>Defines the preprocessor symbol NAME.  </dd> 
<dt><b>-DNAME=DEF</b></dt> 
<dd>Defines the preprocessor symbol NAME with the value DEF.  </dd> 
<dt><b>-UNAME</b></dt> 
<dd>Undefines the preprocessor symbol NAME.  </dd> 
<dt><b>-IDIR</b></dt> 
<dd>Add the directory DIR to the search path for #include directives.  </dd> 
<dt><b>--output-dir</b> <b>DIR</b></dt> 
<dd>Place the generated files into directory DIR.  </dd> 
<dt><b>-d</b>, <b>--debug</b></dt> 
<dd>Print debug information showing the operation of the Slice parser.  </dd> 
<dt><b>--depend</b></dt> 
<dd>Print dependency information to standard output by default, or to the file specified by the --depend-file option. No code is generated when this option is specified.  </dd> 
<dt><b>--depend-xml</b></dt> 
<dd>Print dependency information in XML format to standard output by default, or to the file specified by the --depend-file option. No code is generated when this option is specified.  </dd> 
<dt><b>--depend-file</b> <b>FILE</b></dt> 
<dd>Directs dependency information to the specified file. The output format depends on whether --depend or --depend-xml is also specified.  </dd> 
<dt><b>--validate</b></dt> 
<dd>Checks the provided command-line options for correctness, and does not generate any code.  </dd> 
<dt><b>--header-ext</b> <b>EXT</b></dt> 
<dd>Changes the file extension for the generated header files from the default h to EXT.  </dd> 
<dt><b>--source-ext</b> <b>EXT</b></dt> 
<dd>Changes the file extension for the generated source files from the default cpp to EXT.  </dd> 
<dt><b>--add-header</b> <b>HDR[,GUARD]</b></dt> 
<dd>This option adds an include directive for the specified header at the beginning of the generated source file (preceding any other include directives). If GUARD is specified, the include directive is protected by the specified guard.  </dd> 
<dt><b>--include-dir</b> <b>DIR</b></dt> 
<dd>Modifies #include directives in source files to prepend the path name of each header file with the directory DIR.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-slice2cs/">slice2cs</a></b>(1), <b><a href="/docs/linux/man/1-slice2java/">slice2java</a></b>(1), <b>slice2js</b>(1), <b>slice2matlab</b>(1), <b><a href="/docs/linux/man/1-slice2php/">slice2php</a></b>(1), <b><a href="/docs/linux/man/1-slice2py/">slice2py</a></b>(1), <b><a href="/docs/linux/man/1-slice2rb/">slice2rb</a></b>(1), <b>slice2swift</b>(1)</p>
