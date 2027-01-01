---

title: "omniidl(1)"
name: "omniidl"
section: "1"
letter: "o"
url: "/docs/linux/man/1-omniidl/"
description: "omniidl – omniORB idl compiler"
---

<p>omniidl – omniORB idl compiler</p> <h2>SYNOPSIS</h2>
<pre><code>omniidl [options] -b&lt;back-end&gt; [back-end options] file</code></pre><h2>DESCRIPTION</h2>
<p>omniidl is the omniORB IDL compiler front end. If a back-end is not specified, it checks the input IDL file for validity, and produces no output. Usually, a language mapping back-end is specified, so stubs and skeletons in the target language are produced.</p>
<p>The input files are processed by the C preprocessor before they are parsed by the compiler.</p>
 <h2>COMMON OPTIONS</h2>
<dl> 
<dt><b>-b&lt;backend&gt;</b></dt> 
<dd>Run the specified back-end (e.g., -bcxx = C++, -bpython = Python)</dd> 
<dt><b>-D&lt;name&gt;=&lt;value&gt;</b></dt> 
<dd>Define &lt;name&gt; for the C preprocessor.</dd> 
<dt><b>-U&lt;name&gt;</b></dt> 
<dd>Undefine &lt;name&gt; for the C preprocessor.</dd> 
<dt><b>-I&lt;dir&gt;</b></dt> 
<dd>Include &lt;dir&gt; in the C preprocessor search path.</dd> 
<dt><b>-E</b></dt> 
<dd>Only run the C preprocessor, sending its output to stdout.</dd> 
<dt><b>-Y&lt;cmd&gt;</b></dt> 
<dd>Use &lt;cmd&gt; as the preprocessor instead of the default.</dd> 
<dt><b>-N</b></dt> 
<dd>Do not run the C preprocessor.</dd> 
<dt><b>-Wp&lt;arg&gt;</b></dt> 
<dd>Send &lt;arg&gt; to the C preprocessor.</dd> 
<dt><b>-Wb&lt;arg&gt;</b></dt> 
<dd>Send &lt;arg&gt; to the back-end.</dd> 
<dt><b>-nf</b></dt> 
<dd>Do not warn about unresolved forward declarations.</dd> 
<dt><b>-k</b></dt> 
<dd>Keep comments after declarations, to be used by some back-ends.</dd> 
<dt><b>-K</b></dt> 
<dd>Keep comments before declarations, to be used by some back-ends.</dd> 
<dt><b>-C&lt;dir&gt;</b></dt> 
<dd>Change directory to &lt;dir&gt; before writing output files.</dd> 
<dt><b>-d</b></dt> 
<dd>Dump the parsed IDL then exit, without running a back-end.</dd> 
<dt><b>-p&lt;dir&gt;</b></dt> 
<dd>Use &lt;dir&gt; as a path to find omniidl back-ends.</dd> 
<dt><b>-V</b></dt> 
<dd>Print version information then exit.</dd> 
<dt><b>-u</b></dt> 
<dd>Print usage information.</dd> 
<dt><b>-v</b></dt> 
<dd>Verbose: trace compilation stages.  </dd>
</dl> <h2>C++ BACK-END</h2>
<p>Choose the C++ back-end with <b>-bcxx.</b> The C++ back-end is only available when you have omniORB for C++ installed.</p>
<p>The C++ back-end produces two output files: a header and a stub/skeleton file. By default they are named by appending suffixes <b>.hh</b> and <b>SK.cc</b> to the base name of the input IDL file.</p>
<p>If the <b>-Wba</b> option is specified, then a third file is generated (with default suffix <b>DynSK.cc</b> ), containing code for TypeCode and Any.</p>

 <h2>C++ BACK-END OPTIONS</h2>
<dl> 
<dt><b>-Wbh=&lt;suffix&gt;</b></dt> 
<dd>Use &lt;suffix&gt; instead of .hh</dd> 
<dt><b>-Wbs=&lt;suffix&gt;</b></dt> 
<dd>Use &lt;suffix&gt; instead of SK.cc</dd> 
<dt><b>-Wbd=&lt;suffix&gt;</b></dt> 
<dd>Use &lt;suffix&gt; instead of DynSK.cc. If the same suffix is specified for <b>-Wbs</b> and <b>-Wbd</b> then a single skeleton file containing all the definitions is output.</dd> 
<dt><b>-Wba</b></dt> 
<dd>Generate definitions for TypeCode and Any.</dd> 
<dt><b>-Wbinline</b></dt> 
<dd>Output stubs for #included IDL files in line with the main file.</dd> 
<dt><b>-Wbtp</b></dt> 
<dd>Generate tie implementation skeletons.</dd> 
<dt><b>-Wbtf</b></dt> 
<dd>Generate flattened tie implementation skeletons.</dd> 
<dt><b>-Wbsplice-modules</b></dt> 
<dd>Splice together multiply-opened modules into one.</dd> 
<dt><b>-Wbexample</b></dt> 
<dd>Generate example implementation code.</dd> 
<dt><b>-WbBOA</b></dt> 
<dd>Generate BOA compatible skeletons.</dd> 
<dt><b>-Wbkeep_inc_path</b></dt> 
<dd>Preserve IDL #include paths in generated #include directives.</dd> 
<dt><b>-Wbuse_quotes</b></dt> 
<dd>Use quotes in #include directives (e.g. &quot;foo&quot; rather than &lt;foo&gt;).   </dd>
</dl> <h2>PYTHON BACK-END</h2>
<p>Choose the Python back-end with <b>-bpython.</b> The Python back-end produces Python packages according to the standard IDL to Python mapping, to be used with omniORBpy. The Python back-end is only available when you have omniORBpy installed.</p>
<p>The Python back-end generates Python package directories named after the modules declared in IDL, as required by the IDL to Python mapping. It also creates separate stub files that are imported by the packages.</p>
 <h2>PYTHON BACK-END OPTIONS</h2>
<dl> 
<dt><b>-Wbinline</b></dt> 
<dd>Output stubs for #included IDL files in line with the main file.</dd> 
<dt><b>-Wbglobal=&lt;name&gt;</b></dt> 
<dd>Use &lt;name&gt; as the name for the global IDL scope (default _GlobalIDL).</dd> 
<dt><b>-Wbpackage=&lt;name&gt;</b></dt> 
<dd>Put both Python modules and stub files in package &lt;name&gt;.</dd> 
<dt><b>-Wbmodules=&lt;name&gt;</b></dt> 
<dd>Put Python modules in package &lt;name&gt;</dd> 
<dt><b>-Wbstubs=&lt;name&gt;</b></dt> 
<dd>Put stub files in package &lt;name&gt;  </dd>
</dl> <h2>SEE ALSO</h2>
<p>See the omniORB or omniORBpy manual for full details of <b>omniidl.</b></p>
 <h2>AUTHOR</h2>
<p>Duncan Grisby</p>
