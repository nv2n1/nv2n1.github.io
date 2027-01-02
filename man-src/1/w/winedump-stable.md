---
title: "winedump-stable(1)"
name: "winedump-stable"
section: "1"
letter: "w"
url: "/docs/linux/man/1-winedump-stable/"
description: "winedump – Wine DLL tool"
---

<p>winedump – Wine DLL tool</p> <h2>SYNOPSIS</h2>
<pre><code>winedump [-h | sym sym | spec dll | dump file ] [mode_options]</code></pre><h2>DESCRIPTION</h2>
<p><b>winedump</b> is a Wine tool which aims to help:</p>
<p>- A: Reimplementing a Win32 DLL for use within Wine, or <br/> - B: Compiling a Win32 application with Winelib that uses x86 DLLs</p>
<p>For both tasks in order to be able to link to the Win functions some glue code is needed. This 'glue' comes in the form of a <i>.spec</i> file. The <i>.spec</i> file, along with some dummy code, is used to create a Wine <i>.so</i> corresponding to the Windows DLL. The <b>winebuild</b> program can then resolve calls made to DLL functions.</p>
<p>Creating a <i>.spec</i> file is a labour intensive task during which it is easy to make a mistake. The idea of <b>winedump</b> is to automate this task and create the majority of the support code needed for your DLL. In addition you can have <b>winedump</b> create code to help you re-implement a DLL, by providing tracing of calls to the DLL, and (in some cases) automatically determining the parameters, calling conventions, and return values of the DLL functions.</p>
<p>Another use for this tool is to display (dump) information about a 32bit DLL or PE format image file. When used in this way <b>winedump</b> functions similarly to tools such as pedump provided by many Win32 compiler vendors.</p>
<p>Finally <b>winedump</b> can be also used to demangle C++ symbols.</p> <h2>MODES</h2>
<p><b>winedump</b> can be used in several different modes. The first argument to the program determines the mode <b>winedump</b> will run in.</p>
<dl> 
<dt><b>-h</b></dt> 
<dd>Help mode. Basic usage help is printed.</dd> 
<dt><b>dump</b></dt> 
<dd>To dump the contents of a file.</dd> 
<dt><b>spec</b></dt> 
<dd>For generating .spec files and stub DLLs.</dd> 
<dt><b>sym</b></dt> 
<dd>Symbol mode. Used to demangle C++ symbols.</dd>
</dl> <h2>OPTIONS</h2>
<p>Mode options depend on the mode given as the first argument.</p> <h3>Help mode</h3>
<p>No options are used. The program prints the help info and then exits.</p> <h3>Dump mode</h3>
<dl> 
<dt><i>file</i></dt> 
<dd>Dumps the contents of <i>file</i>. Various file formats are supported (PE, NE, LE, Minidumps, .lnk).</dd> 
<dt><b>-C</b></dt> 
<dd>Turns on symbol demangling.</dd> 
<dt><b>-f</b></dt> 
<dd>Dumps file header information. This option dumps only the standard PE header structures, along with the COFF sections available in the file.</dd> 
<dt><b>-j </b><i>dir_name</i></dt> 
<dd>Dumps only the content of directory <i>dir_name</i>, for files which header points to directories. For PE files, the <b>import</b>, <b>export</b>, <b>debug</b>, <b>resource</b>, <b>tls</b>, <b>loadcfg</b>, <b>clr</b>, <b>reloc</b> and <b>except</b> directories, as well as the <b>apiset</b> section, are implemented. For NE files, the <b>export</b> and <b>resource</b> directories are implemented.</dd> 
<dt><b>-x</b></dt> 
<dd>Dumps everything. This command prints all available information (including all available directories - see <b>-j</b> option) about the file. You may wish to pipe the output through <b>more</b>/<b>less</b> or into a file, since a lot of output will be produced.</dd> 
<dt><b>-G</b></dt> 
<dd>Dumps contents of debug section if any (for now, only stabs information is supported).</dd>
</dl> <h3>Spec mode</h3>
<dl> 
<dt><i>dll</i></dt> 
<dd>Use <i>dll</i> for input file and generate implementation code.</dd> 
<dt><b>-I </b><i>dir</i></dt> 
<dd>Look for prototypes in <i>dir</i> (implies <b>-c</b>). In the case of Windows DLLs, this could be either the standard include directory from your compiler, or a SDK include directory. If you have a text document with prototypes (such as documentation) that can be used also, however you may need to delete some non-code lines to ensure that prototypes are parsed correctly. The <i>dir</i> argument can also be a file specification (e.g. <i>include/*</i>). If it contains wildcards you must quote it to prevent the shell from expanding it. If you have no prototypes, specify <i>/dev/null</i> as <i>dir</i>. <b>winedump</b> may still be able to generate some working stub code for you.</dd> 
<dt><b>-c</b></dt> 
<dd>Generate skeleton code (requires <b>-I</b>). This option tells <b>winedump</b> to create function stubs for each function in the DLL. As <b>winedump</b> reads each exported symbol from the source DLL, it first tries to demangle the name. If the name is a C++ symbol, the arguments, class and return value are all encoded into the symbol name. Winedump converts this information into a C function prototype. If this fails, the file(s) specified in the <b>-I</b> argument are scanned for a function prototype. If one is found it is used for the next step of the process, code generation.</dd> 
<dt><b>-t</b></dt> 
<dd>TRACE arguments (implies <b>-c</b>). This option produces the same code as <b>-c</b>, except that arguments are printed out when the function is called. Structs that are passed by value are printed as &quot;struct&quot;, and functions that take variable argument lists print &quot;...&quot;.</dd> 
<dt><b>-f </b><i>dll</i></dt> 
<dd>Forward calls to <i>dll</i> (implies <b>-t</b>). This is the most complicated level of code generation. The same code is generated as <b>-t</b>, however support is added for forwarding calls to another DLL. The DLL to forward to is given as <i>dll</i>.</dd> 
<dt><b>-D</b></dt> 
<dd>Generate documentation. By default, <b>winedump</b> generates a standard comment at the header of each function it generates. Passing this option makes <b>winedump</b> output a full header template for standard Wine documentation, listing the parameters and return value of the function.</dd> 
<dt><b>-o </b><i>name</i></dt> 
<dd>Set the output dll name (default: <b>dll</b>). By default, if <b>winedump</b> is run on DLL <i>foo</i>, it creates files <i>foo.spec</i>, <i>foo_main.c</i> etc, and prefixes any functions generated with <i>FOO_</i>. If <b>-o </b><i>bar</i> is given, these will become <i>bar.spec</i>, <i>bar_main.c</i> and <i>BAR_</i> respectively. This option is mostly useful when generating a forwarding DLL.</dd> 
<dt><b>-C</b></dt> 
<dd>Assume __cdecl calls (default: __stdcall). If winebuild cannot determine the calling convention, __stdcall is used by default, unless this option has been given. Unless <b>-q</b> is given, a warning will be printed for every function that <b>winedump</b> determines the calling convention for and which does not match the assumed calling convention.</dd> 
<dt><b>-s </b><i>num</i></dt> 
<dd>Start prototype search after symbol <i>num</i>.</dd> 
<dt><b>-e </b><i>num</i></dt> 
<dd>End prototype search after symbol <i>num</i>. By passing the <b>-s</b> or <b>-e</b> options you can have <b>winedump</b> try to generate code for only some functions in your DLL. This may be used to generate a single function, for example, if you wanted to add functionality to an existing DLL.</dd> 
<dt><b>-S </b><i>symfile</i></dt> 
<dd>Search only prototype names found in <i>symfile</i>. If you want to only generate code for a subset of exported functions from your source DLL, you can use this option to provide a text file containing the names of the symbols to extract, one per line. Only the symbols present in this file will be used in your output DLL.</dd> 
<dt><b>-q</b></dt> 
<dd>Don't show progress (quiet). No output is printed unless a fatal error is encountered.</dd> 
<dt><b>-v</b></dt> 
<dd>Show lots of detail while working (verbose). There are 3 levels of output while <b>winedump</b> is running. The default level, when neither <b>-q</b> or <b>-v</b> are given, prints the number of exported functions found in the dll, followed by the name of each function as it is processed, and a status indication of whether it was processed OK. With <b>-v</b> given, a lot of information is dumped while <b>winedump</b> works: this is intended to help debug any problems.</dd>
</dl> <h3>Sym mode</h3>
<dl> 
<dt><i>sym</i></dt> 
<dd>Demangles C++ symbol <i>sym</i> and then exits.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>function_grep.pl</dt> 
<dd>Perl script used to retrieve a function prototype.</dd>
</dl>
<p>Files output in <b>spec</b> mode for <i>foo.dll</i>:</p>
<dl> 
<dt>foo.spec</dt> 

</dl>
<p>This is the <i>.spec</i> file.</p>
<dl> 
<dt>foo_dll.h, foo_main.c</dt> 

</dl>
<p>These are the source code files containing the minimum set of code to build a stub DLL. The C file contains one function, <i>FOO_Init</i>, which does nothing (but must be present).</p>
<dl> 
<dt>Makefile.in</dt> 

</dl>
<p>This is a template for <b>configure</b> to produce a makefile. It is designed for a DLL that will be inserted into the Wine source tree.</p> <h2>BUGS</h2>
<p>C++ name demangling is not fully in sync with the implementation in msvcrt. It might be useful to submit your C++ name to the testsuite for msvcrt.</p>
<p>Bugs can be reported on the <a href="https://bugs.winehq.org"><b>Wine bug tracker</b></a>.</p> <h2>AUTHORS</h2>
<p>Jon P. Griffiths &lt;jon_p_griffiths at yahoo dot com&gt; <br/> Michael Stefaniuc &lt;mstefani at redhat dot com&gt;</p> <h2>AVAILABILITY</h2>
<p><b>winedump</b> is part of the Wine distribution, which is available through WineHQ, the <a href="https://www.winehq.org/"><b>Wine development headquarters</b></a>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-wine/">wine</a></b>(1) <br/> <a href="https://www.winehq.org/help"><b>Wine documentation and support</b></a>.</p>
