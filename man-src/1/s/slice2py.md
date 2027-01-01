---

title: "slice2py(1)"
name: "slice2py"
section: "1"
letter: "s"
url: "/docs/linux/man/1-slice2py/"
description: "slice2py – The Slice to Python compiler."
---

<p>slice2py – The Slice to Python compiler.</p>
 <h2>SYNOPSIS</h2>
<pre><code>slice2py [options] [files]</code></pre><h2>DESCRIPTION</h2>
<p>slice2py compiles Slice files to Python. The macro __SLICE2PY__ is defined during this compilation.</p>
<p>Full documentation for slice2py is available online at: <br/> https://docs.zeroc.com/ice/3.8/python/using-the-slice-compilers</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Displays a help message.  </dd> 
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
<dt><b>--all</b></dt> 
<dd>Generate code for all Slice definitions, including those from included files.  </dd> 
<dt><b>--prefix</b> <b>PREFIX</b></dt> 
<dd>Use PREFIX as the prefix for generated file names.  </dd> 
<dt><b>--no-package</b></dt> 
<dd>Do not generate Python package hierarchy.  </dd> 
<dt><b>--build-package</b></dt> 
<dd>Only generate Python package hierarchy.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-slice2cpp/">slice2cpp</a></b>(1), <b><a href="/docs/linux/man/1-slice2cs/">slice2cs</a></b>(1), <b><a href="/docs/linux/man/1-slice2java/">slice2java</a></b>(1), <b>slice2js</b>(1), <b>slice2matlab</b>(1), <b><a href="/docs/linux/man/1-slice2php/">slice2php</a></b>(1), <b><a href="/docs/linux/man/1-slice2rb/">slice2rb</a></b>(1), <b>slice2swift</b>(1)</p>
