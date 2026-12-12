---

title: "slice2cpp(1)"
name: "slice2cpp"
section: "1"
letter: "s"
url: "/docs/linux/man/1-slice2cpp/"
description: "slice2cpp – The Slice to C++ compiler."
---

<p> slice2cpp &#8211; The Slice to C++ compiler.</p>
<h2>SYNOPSIS</h2>
<p> slice2cpp [options] [files] </p>
<h2>DESCRIPTION</h2>
<p> slice2cpp compiles Slice files to C++. </p>
<p> Full documentation for slice2cpp is available online at:<br/>
 &quot;<a rel="nofollow" href="http://doc.zeroc.com/display/Ice/slice2cpp+Command-Line+Options">http://doc.zeroc.com/display/Ice/slice2cpp+Command-Line+Options</a>&quot;. </p>
<h2>OPTIONS</h2>
<dl>
<dt><code>-h</code>, <code>--help</code></dt>
<dd>
 Displays help message. </dd>
<dt><code>-v</code>, <code>--version</code></dt>
<dd> Displays the compiler version. </dd>
<dt><code>-DNAME</code></dt>
<dd>
 Defines the preprocessor symbol NAME. </dd>
<dt><code>-DNAME=DEF</code></dt>
<dd>
 Defines the preprocessor symbol NAME with the value DEF. </dd>
<dt><code>-UNAME</code></dt>
<dd>
 Undefines the preprocessor symbol NAME. </dd>
<dt><code>-IDIR</code></dt>
<dd>
 Add the directory DIR to the search path for #include directives. </dd>
<dt><code>-E</code></dt>
<dd>
 Print the preprocessor output on stdout. </dd>
<dt><code>--output-dir</code> <code>DIR</code></dt>
<dd>
 Place the generated files into directory DIR. </dd>
<dt><code>-d</code>, <code>--debug</code></dt>
<dd>
 Print debug information showing the operation of the Slice parser. </dd>
<dt><code>--ice</code></dt>
<dd>
 Permit use of the normally reserved prefix Ice for identifiers. Use this option only when compiling the source code for the Ice run time. </dd>
<dt><code>--underscore</code></dt>
<dd>
 Permit use of underscores in Slice identifiers. </dd>
<dt><code>--header-ext</code> <code>EXT</code></dt>
<dd>
 Changes the file extension for the generated header files from the default h to EXT. </dd>
<dt><code>--source-ext</code> <code>EXT</code></dt>
<dd>
 Changes the file extension for the generated source files from the default cpp to EXT. </dd>
<dt><code>--add-header</code> <code>HDR[,GUARD]</code></dt>
<dd>
 This option adds an include directive for the specified header at the beginning of the generated source file (preceding any other include directives). If GUARD is specified, the include directive is protected by the specified guard. </dd>
<dt><code>--include-dir</code> <code>DIR</code></dt>
<dd>
 Modifies #include directives in source files to prepend the path name of each header file with the directory DIR. </dd>
<dt><code>--impl</code></dt>
<dd>
 Generate sample implementation files. This option will not overwrite an existing file. </dd>
<dt><code>--depend</code></dt>
<dd> Prints makefile dependency information to standard output. </dd>
<dt><code>--dll-export</code> <code>SYMBOL</code></dt>
<dd>
 Use SYMBOL to control DLL exports or imports. This option allows you to selectively export or import global symbols in the generated code. </dd>
<dt><code>--checksum</code></dt>
<dd>
 Generate checksums for Slice definitions. </dd>
<dt><code>--stream</code></dt>
<dd>
 Generate streaming helper functions for Slice types. </dd>
</dl>
<h2>SEE ALSO</h2>
<p> <code><a href="/docs/linux/man/1-slice2cs/">slice2cs</a></code>(1), <code><a href="/docs/linux/man/1-slice2freeze/">slice2freeze</a></code>(1), <code><a href="/docs/linux/man/1-slice2freezej/">slice2freezej</a></code>(1), <code><a href="/docs/linux/man/1-slice2html/">slice2html</a></code>(1), <code><a href="/docs/linux/man/1-slice2java/">slice2java</a></code>(1), <code><a href="/docs/linux/man/1-slice2php/">slice2php</a></code>(1), <code><a href="/docs/linux/man/1-slice2py/">slice2py</a></code>(1), <code><a href="/docs/linux/man/1-slice2rb/">slice2rb</a></code>(1) </p>
