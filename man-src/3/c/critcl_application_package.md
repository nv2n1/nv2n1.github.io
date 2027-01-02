---
title: "critcl_application_package(3)"
name: "critcl_application_package"
section: "3"
letter: "c"
url: "/docs/linux/man/3-critcl_application_package/"
description: "critcl_application_package – CriTcl Application Package Reference"
---

<p>critcl_application_package – CriTcl Application Package Reference</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.6</p><p>package require critcl::app ?3.3.1?</p><p>package require critcl ?3.3.1?</p><p>package require platform ?1.0.2?</p><p>package require cmdline</p><p>::critcl::app::main commandline</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>Be welcome to the <i>C Runtime In Tcl</i> (short: <i>CriTcl</i>), a system for embedding and using C code from within <i>Tcl</i> [http://core.tcl-lang.org/tcl] scripts.</p>
<p>This document is the reference manpage for the <b>critcl::app</b> package. Its intended audience are developers working on critcl's internals. These commands are not needed to simply write a <i>CriTcl script</i>. If you are in need of an overview of the whole system instead, please go and read the <i>Introduction To CriTcl</i>.</p>
<p>This package resides in the Application Layer of CriTcl.</p>

<pre>*================*
|Applications    |
| critcl         |
| critcl::app    |
*================*
+----------------+
|Core Packages   |
| critcl         |
| critcl::util   |
+----------------+
+----------------+
|Support Packages|
| stubs::*       |
| md5, platform  |
|  ...           |
+----------------+
</pre>
<p>, implementing the functionality of the <i>CriTcl Application</i>, and through this, the mode <b>generate package</b>. The actual application is (only) a shim wrapping around this package. It itself is build on top of the core package <b>critcl</b>.</p> <h2>API</h2>
<p>The package exports a single command</p>
<dl> 
<dt><b>::critcl::app::main</b> <i>commandline</i></dt> 
<dd>The <i>commandline</i> is a list of zero or more options followed by zero or more <i>CriTcl script</i> files. By default, the <i>CriTcl script</i> files are build and the results cached. This cuts down on the time needed to load the package. The last occurrence of <b>-pkg</b> and <b>-tea</b>, if provided, selects the corresponding alternative mode of operations. For a larger set of examples please see section &quot;Building CriTcl Packages&quot; in the document about <i>Using CriTcl</i>.</dd>
</dl>
<p>The options are:</p> <h2>OPTIONS</h2>
<p>The following options are understood:</p>
<dl> 
<dt><b>-v</b></dt> 
 
<dt><b>--version</b></dt> 
<dd>Print the version to <b>stdout</b> and exit.</dd> 
<dt><b>-I</b> path</dt> 
<dd>Arranges for the compiler to search <i>path</i> for headers. Uses of this option are cumulative.</dd>
</dl>
<p>Ignored when generating a TEA package (see option <b>-tea</b> below).</p>
<dl> 
<dt><b>-L</b> path</dt> 
<dd>Arranges for the linker to search <i>path</i>. Uses of this option are cumulative.</dd>
</dl>
<p>Ignored when generating a TEA package (see option <b>-tea</b> below).</p>
<dl> 
<dt><b>-cache</b> path</dt> 
<dd>Sets <i>path</i> as the directory to use as the result cache. The default is &quot;<i>~/.critcl/&lt;platform&gt;</i>&quot;, or &quot;<i>~/.critcl/&lt;pid&gt;.&lt;epoch&gt;</i>&quot; when generating a package. See option <b>-pkg</b>, below.</dd>
</dl>
<p>Ignored when generating a TEA package (see option <b>-tea</b> below).</p>
<dl> 
<dt><b>-clean</b></dt> 
<dd>Arranges for all files and directories in the result cache to be deleted before compilation begins. <p>Ignored when generating a package because this mode starts out with a unique and empty result cache. See option <b>-pkg</b>, below.</p> </dd>
</dl>
<p>Ignored when generating a TEA package (see option <b>-tea</b> below).</p>
<dl> 
<dt><b>-config</b> path</dt> 
<dd>Provides a custom configuration file. By default a configuration included in the system core is used. When specified multiple times the last value is used.</dd>
</dl>
<p>Ignored when generating a TEA package (see option <b>-tea</b> below).</p>
<dl> 
<dt><b>-debug</b> mode</dt> 
<dd>Activates one of the following debugging modes:</dd>
</dl> <dl> 
<dt><b>memory</b></dt> 
<dd>Track and report memory allocations made by the Tcl core.</dd> 
<dt><b>symbols</b></dt> 
<dd>Compile all &quot;<i>.c</i>&quot; files with debugging symbols.</dd> 
<dt><b>all</b></dt> 
<dd>Both <b>memory</b> and <b>symbols</b>.</dd>
</dl> <p>Ignored when generating a TEA package (see option <b>-tea</b> below). Uses of this option are cumulative.</p>
<dl> 
<dt><b>-disable</b> name</dt> 
<dd>Sets the value of the custom build configuration option <i>name</i> to <b>false</b>. It is equivalent to &quot;-with-<i>name</i> 0&quot;.</dd>
</dl>
<p>Validated only if one of the input files for the <i>CriTcl script</i> actually defines and uses a custom build configuration option with that <i>name</i>.</p>
<p>Ignored when generating a TEA package (see option <b>-tea</b> below).</p>
<dl> 
<dt><b>-enable</b> name</dt> 
<dd>Sets the value of the custom build configuration option <i>name</i> to <b>true</b>. It is equivalent to &quot;-with-<i>name</i> 1&quot;.</dd>
</dl>
<p>Validated only if one of the input files for the <i>CriTcl script</i> actually defines and uses a custom build configuration option with that <i>name</i>.</p>
<p>Ignored when generating a TEA package (see option <b>-tea</b> below).</p>
<dl> 
<dt><b>-force</b></dt> 
<dd>Forces compilation even if a shared library for the file already exists. Unlike cleaning the cache, this is lazy in the destruction of files and only affects relevant files. <p>Ignored when generating a package (see option <b>-pkg</b>, below), which starts out with a unique and empty result cache.</p> </dd>
</dl>
<p>Ignored when generating a TEA package (see option <b>-tea</b> below).</p>
<dl> 
<dt><b>-help</b></dt> 
<dd>Prints a short description of command line syntax and options and then exits the application.</dd> 
<dt><b>-keep</b></dt> 
<dd>Causes the system to cache compiled &quot;<i>.c</i>&quot; files. Also prevents the deletion of the unique result cache used by the run when generating a package (see option <b>-pkg</b> below), Intended for debugging of <b>critcl</b> itself, where it may be necessary to inspect the generated C code.</dd>
</dl>
<p>Ignored when generating a TEA package (see option <b>-tea</b> below).</p>
<dl> 
<dt><b>-libdir</b> directory</dt> 
<dd>Adds <i>directory</i> to the list of directories the linker searches for libraries in (like <b>-L</b>). With <b>-pkg</b>, generated packages are saved in <i>directory</i>. When specified multiple times the last value is used. The default is &quot;<i>lib</i>&quot;, resolved relative to the current working directory.</dd> 
<dt><b>-includedir</b> directory</dt> 
<dd>Adds <i>directory</i> to the list of directories the compiler searches for headers in. With <b>-pkg</b>, generated header files are saved in <i>directory</i>. Uses of this option are cumulative. The last value is used as the destination for generated header files. The default is the relative directory &quot;<i>include</i>&quot;, resolved relative to the current working directory.</dd>
</dl>
<p>Ignored when generating a TEA package (see option <b>-tea</b> below).</p>
<dl> 
<dt><b>-pkg</b></dt> 
<dd>Generates a package from the <i>CriTcl script</i> files. Input files are processed first as usual, but are then bundled into a single library, with additional generated files to form the library into a standard Tcl package. <p>generation. If both options, i.e. <b>-pkg</b> and <b>-tea</b> are specified the last one specified wins.</p> <p>Options <b>-clean</b> and <b>-force</b> are ignored. <b>-libdir</b> is relevant in both this and <b>-tea</b> mode.</p> <p>The basename of the first file is the name of the package to generate. If its file extension indicates a shared library (&quot;<i>.so</i>&quot;, &quot;<i>.sl</i>&quot;, &quot;<i>.dylib</i>&quot;, and &quot;<i>.dll</i>&quot;) it is also removed from the set of input files. Each <i>CriTcl script</i> file is kept as part of the input. A single file without a suffix is assumed to be a <i>CriTcl script</i>. A file without a suffix, but other input files following is treated like the name of a shared library proper, and removed from the set of input files.</p> <p>Examples:</p> </dd>
</dl> <pre>	... -pkg ... foo
	=&gt; Package name is: foo
	=&gt; Input file is:   foo.tcl
</pre> <pre>	... -pkg ... foo bar.tcl
	=&gt; Package name is: foo
	=&gt; Input file is:   bar.tcl
</pre> <pre>	... -pkg ... foo.tcl
	=&gt; Package name is: foo
	=&gt; Input file is:   foo.tcl
</pre> <pre>	... -pkg ... foo.so bar.tcl
	=&gt; Package name is: foo
	=&gt; Input file is:   bar.tcl
</pre> <dl> 
<dt><b>-show</b></dt> 
<dd>Prints the configuration of the chosen target to <b>stdout</b> and then exits. Set <b>-target</b>, below.</dd> 
<dt><b>-showall</b></dt> 
<dd>Prints the whole chosen configuration file to <b>stdout</b> and then exits. See <b>-config</b>, above.</dd> 
<dt><b>-target</b> name</dt> 
<dd>Overrides the default choice of build target. Only the last occurrence of this option is used. The named target must exist in the chosen configuration file. Use <b>-targets</b> (see below) to get a list of the acceptable targets. Use <b>-config</b> to select the configuration file.</dd>
</dl>
<p>Ignored when generating a TEA package (see option <b>-tea</b> below).</p>
<dl> 
<dt><b>-targets</b></dt> 
<dd>Prints the list of all known targets from the chosen configuration file to <b>stdout</b> and then exits. Use <b>-config</b> to select the configuration file.</dd> 
<dt><b>-tea</b></dt> 
<dd>Like <b>-pkg</b>, except no binaries are generated. Creates a directory hierarchy containing the <i>CriTcl script</i>, its companion files, and a TEA-conformant build system with most of the needed support code, including copies of the critcl packages. <p>If both <b>-pkg</b> and <b>-tea</b> are specified the last occurrence wins.</p> <p><b>-I</b>, <b>-L</b>, <b>-clean</b>, <b>-force</b>, <b>-cache</b>, <b>-includedir</b>, <b>-enable</b>, <b>-disable</b>, and <b>-with-</b><b>FOO</b> are ignored. In contrast, the option <b>-libdir</b> is relevant in both this and <b>-pkg</b> mode.</p> <p>The basename of the first file is the name of the package to generate. If its file extension indicates a shared library (&quot;<i>.so</i>&quot;, &quot;<i>.sl</i>&quot;, &quot;<i>.dylib</i>&quot;, and &quot;<i>.dll</i>&quot;) it is also removed from the set of input files. Each <i>CriTcl script</i> file is kept as part of the input. A single file without a suffix is assumed to be a <i>CriTcl script</i>. A file without a suffix, but other input files following is treated like the name of a shared library proper, and removed from the set of input files.</p> <p>Examples:</p> </dd>
</dl> <pre>	... -tea ... foo
	=&gt; Package name is: foo
	=&gt; Input file is:   foo.tcl
</pre> <pre>	... -tea ... foo bar.tcl
	=&gt; Package name is: foo
	=&gt; Input file is:   bar.tcl
</pre> <pre>	... -tea ... foo.tcl
	=&gt; Package name is: foo
	=&gt; Input file is:   foo.tcl
</pre> <pre>	... -tea ... foo.so bar.tcl
	=&gt; Package name is: foo
	=&gt; Input file is:   bar.tcl
</pre> <dl> 
<dt><b>-with-</b><b>name</b> value</dt> 
<dd>This option sets the value of the custom build configuration option <i>name</i> to <i>value</i>. <p>The information is validated only if one of the &quot;<i>.critcl</i>&quot; input files actually defines and uses a custom build configuration option with that <i>name</i>.</p> </dd>
</dl>
<p>Ignored when generating a TEA package (see option <b>-tea</b> below).</p> <h2>MODES OF OPERATION/USE</h2>
<p>CriTcl can be used in three different modes of operation, called</p>
<dl> 
<dt>[1]</dt> 
<dd><i>Compile &amp; Run</i>, and</dd> 
<dt>[2]</dt> 
<dd><i>Generate Package</i></dd> 
<dt>[3]</dt> 
<dd><i>Generate TEA Package</i></dd>
</dl>
<p><i>Compile &amp; Run</i> was the original mode and is the default for <i>critcl_pkg</i>. Collects the C fragments from the <i>CriTcl script</i>, builds them as needed, and caches the results to improve load times later.</p>
<p>The second mode, <i>Generate Package</i>, was introduced to enable the creation of (prebuilt) deliverable packages which do not depend on the existence of a build system, i.e. C compiler, on the target machine. This was originally done through the experimental <b>Critbind</b> tool, and is now handled by the <i>CriTcl Application</i>, also named <b>critcl</b>.</p>
<p>Newly introduced with CriTcl version 3 is <i>Generate TEA Package</i>. This mode constructs a directory hierarchy from the package which can later be built like a regular TEA package, i.e. using</p> <pre>	.../configure --prefix ...
	make all isntall
</pre> <h2>PACKAGE STRUCTURE</h2>
<p>Packages generated by critcl have the following basic structure:</p> <pre>&lt;TOP&gt;
+- pkgIndex.tcl
+- critcl-rt.tcl
+- license.terms (optional)
|
+- tcl (optional)
|  +- &lt;tsources files&gt;
|
+- &lt;platform&gt;
   +- &lt;shared library&gt;
</pre> <p><i>Notes</i></p>
<dl> 
<dt>[1]</dt> 
<dd>The file &quot;<i>pkgIndex.tcl</i>&quot; is the standard package index file expected by Tcl's package management. It is sourced during a search for packages, and declares the package to Tcl with its files, and how to handle them.</dd> 
<dt>[2]</dt> 
<dd>The file &quot;<i>critcl-rt.tcl</i>&quot; is a helper file containing the common code used by &quot;<i>pkgIndex.tcl</i>&quot; to perform its tasks.</dd> 
<dt>[3]</dt> 
<dd>The file &quot;<i>license.terms</i>&quot; is optional and appears only if the &quot;<i>.critcl</i>&quot; file the package is generated from used the command <b>critcl::license</b> to declare package author and license.</dd> 
<dt>[4]</dt> 
<dd>All files declared with the command <b>critcl::tsources</b> are put into the sub-directory &quot;<i>tcl</i>&quot;.</dd> 
<dt>[5]</dt> 
<dd>The shared library generated by critcl is put into a platform-specific sub-directory.</dd>
</dl>
<p>The whole structure, and especially the last point, enable us to later merge the results (for the same package, and version) for multiple target platforms into a single directory structure without conflict, by simply copying the top directories over each other. The only files which can conflict are in the &lt;TOP&gt; and &quot;<i>tcl</i>&quot; directories, and for these we know that they are identical across targets. The result of such a merge would look like:</p> <pre>&lt;TOP&gt;
+- pkgIndex.tcl
+- critcl-rt.tcl
+- license.terms (optional)
|
+- tcl (optional)
|  +- &lt;tsources files&gt;
|
+- &lt;platform1&gt;
|  +- &lt;shared library1&gt;
+- &lt;platform2&gt;
|  +- &lt;shared library2&gt;
...
+- &lt;platformN&gt;
   +- &lt;shared libraryN&gt;
</pre> <h2>AUTHORS</h2>
<p>Jean Claude Wippler, Steve Landers, Andreas Kupries</p> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report them at <i>https://github.com/andreas-kupries/critcl/issues</i>. Ideas for enhancements you may have for either package, application, and/or the documentation are also very welcome and should be reported at <i>https://github.com/andreas-kupries/critcl/issues</i> as well.</p> <h2>KEYWORDS</h2>
<p>C code, Embedded C Code, calling C code from Tcl, code generator, compile &amp; run, compiler, dynamic code generation, dynamic compilation, generate package, linker, on demand compilation, on-the-fly compilation</p> <h2>CATEGORY</h2>
<p>Glueing/Embedded C code</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) Jean-Claude Wippler
Copyright (c) Steve Landers
Copyright (c) 2011-2024 Andreas Kupries
</pre>
