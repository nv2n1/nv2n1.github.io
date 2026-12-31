---

title: "iverilog(1)"
name: "iverilog"
section: "1"
letter: "i"
url: "/docs/linux/man/1-iverilog/"
description: "iverilog – Icarus Verilog compiler"
---

<p>iverilog – Icarus Verilog compiler</p>
 <h2>SYNOPSIS</h2>
<pre><code>iverilog [-EiRSuVv] [-Bpath] [-ccmdfile|-fcmdfile] [-Dmacro[=defn]] [-Pparameter=value] [-pflag=value] [-dname] [-g1995|-g2001|-g2005|-g2005-sv|-g2009|-g2012|-g&lt;feature&gt;] [-Iincludedir] [-Lmoduledir] [-mmodule] [-M[mode=]file] [-Nfile] [-ooutputfilename] [-stopmodule] [-ttype] [-Tmin/typ/max] [-Wclass] [-ypath] [-lfile] sourcefile</code></pre><h2>DESCRIPTION</h2>
<p><i>iverilog</i> is a compiler that translates Verilog source code into executable programs for simulation, or other netlist formats for further processing. The main target is <i>vvp</i> for simulation.</p>
 <h2>OPTIONS</h2>
<p><i>iverilog</i> accepts the following options:</p>
<dl> 
<dt><b>-B<i>base</i></b></dt> 
<dd>The <i>iverilog</i> program uses external programs and configuration files to preprocess and compile the Verilog source. Normally, the path used to locate these tools is built into the <i>iverilog</i> program. However, the <b>-B</b> switch allows the user to select a different set of programs. The path given is used to locate <i>ivlpp</i>, <i>ivl</i>, code generators and the VPI modules.</dd> 
<dt><b>-c<i>file</i> -f<i>file</i></b></dt> 
<dd>These flags specify an input file that contains a list of Verilog source files. This is similar to the <i>command file</i> of other Verilog simulators, in that it is a file that contains the file names instead of taking them on the command line. See <b>Command Files</b> below.</dd> 
<dt><b>-D<i>macro</i></b></dt> 
<dd>Defines macro <i>macro</i> with the string `1' as its definition. This form is normally only used to trigger ifdef conditionals in the Verilog source.</dd> 
<dt><b>-D<i>macro=defn</i></b></dt> 
<dd>Defines macro <i>macro</i> as <i>defn</i>.</dd> 
<dt><b>-P<i>parameter=value</i></b></dt> 
<dd>Override (i.e. defparam) a parameter in a root module. This allows the user to override at compile time (defparam) a parameter in a root module instance. For example, <b>-Pmain.foo=2</b> overrides the parameter foo in the root instance main with the value 2 and <b>-Pmain.foos='&quot;New string value&quot;'</b> will override the parameter foos in the root instance main with the value &quot;New string value&quot;.</dd> 
<dt><b>-d<i>name</i></b></dt> 
<dd>Activate a class of compiler debugging messages. The <b>-d</b> switch may be used as often as necessary to activate all the desired messages. Supported names are scopes, eval_tree, elaborate, and synth2; any other names are ignored.</dd> 
<dt><b>-E</b></dt> 
<dd>Preprocess the Verilog source, but do not compile it. The output file is the Verilog input, but with file inclusions and macro references expanded and removed. This is useful, for example, to preprocess Verilog source for use by other compilers.</dd> 
<dt><b>-g1995<i>|</i>-g2001<i>|</i>-g2001-noconfig<i>|</i>-g2005<i>|</i>-g2005-sv<i>|</i>-g2009<i>|</i>-g2012</b></dt> 
<dd>Select the Verilog language <i>generation</i> to support in the compiler. This selects between <i>IEEE1364-1995</i>, <i>IEEE1364-2001</i>, <i>IEEE1364-2005</i>, <i>IEEE1800-2005</i>, <i>IEEE1800-2009</i>, or <i>IEEE1800-2012</i>. Icarus Verilog currently defaults to the <i>IEEE1364-2005</i> generation of the language. This flag is used to restrict the language to a set of keywords/features, this allows simulation of older Verilog code that may use newer keywords and for compatibility with other tools. Much of the <i>IEEE1800</i> generations functionality is not currently supported. The <i>IEEE1800</i> generations do parse all the keywords, so they can be used to verify that <i>IEEE1364</i> compliant Verilog code does not use any of the new <i>IEEE1800</i> keywords.</dd> 
<dt><b>-gverilog-ams<i>|</i>-gno-verilog-ams</b></dt> 
<dd>Enable or disable (default) support for Verilog-AMS. Very little Verilog-AMS specific functionality is currently supported.</dd> 
<dt><b>-gassertions<i>|</i>-gsupported-assertions<i>|</i>-gno-assertions</b></dt> 
<dd>Enable (default) or disable SystemVerilog assertions. When enabled, assertion statements are elaborated. When disabled, assertion statements are parsed but ignored. The <b>-gsupported-assertions</b> option only enables assertions that are currently supported by the compiler.</dd> 
<dt><b>-gspecify<i>|</i>-gno-specify</b></dt> 
<dd>Enable or disable (default) specify block support. When enabled, specify block code is elaborated. When disabled, specify blocks are parsed but ignored. Specify blocks are commonly not needed for RTL simulation, and in fact can hurt performance of the simulation. However, disabling specify blocks reduces accuracy of full-timing simulations.</dd> 
<dt><b>-ginterconnect<i>|</i>-gno-interconnect</b></dt> 
<dd>Enable or disable (default) SDF interconnect support. When enabled, input and output buffers will be added to modules, so that VVP can add interconnection delays. This option is commonly not needed for RTL simulation, and in fact can hurt performance of the simulation. However, disabling interconnection delays reduces accuracy of full-timing simulations.</dd> 
<dt><b>-gstd-include<i>|</i>-gno-std-include</b></dt> 
<dd>Enable (default) or disable the search of a standard installation include directory after all other explicit include directories. This standard include directory is a convenient place to install standard header files that a Verilog program may include.</dd> 
<dt><b>-grelative-include<i>|</i>-gno-relative-include</b></dt> 
<dd>Enable or disable (default) adding the local files directory to the beginning of the include file search path. This allows files to be included relative to the current file not the more common files are only found in the working directory or in the specified include file search path.</dd> 
<dt><b>-gxtypes<i>|</i>-gno-xtypes</b></dt> 
<dd>Enable (default) or disable support for extended types. Enabling extended types allows for new types that are supported by Icarus Verilog as extensions beyond the baseline Verilog. It may be necessary to disable extended types if compiling code that clashes with the few new keywords used to implement the type system.</dd> 
<dt><b>-gio-range-error<i>|</i>-gno-io-range-error</b></dt> 
<dd>The standards requires that a vectored port have matching ranges for its port declaration as well as any net/register declaration. It was common practice in the past to only specify the range for the net/register declaration and some tools still allow this. By default any mismatch is reported as a error. Using <b>-gno-io-range-error</b> will produce a warning instead of a fatal error for the case of a vectored net/register and a scalar port declaration. This warning is included in the <b>anachronisms</b> category.</dd> 
<dt><b>-gstrict-ca-eval<i>|</i>-gno-strict-ca-eval</b></dt> 
<dd>The standard requires that if any input to a continuous assignment expression changes value, the entire expression is re-evaluated. By default, parts of the expression that do not depend on the changed input value(s) are not re-evaluated. If an expression contains a call to a function that doesn't depend solely on its input values or that has side effects, the resulting behavior will differ from that required by the standard. Using <b>-gstrict-ca-eval</b> will force standard compliant behavior (with some loss in performance).</dd> 
<dt><b>-gstrict-expr-width<i>|</i>-gno-strict-expr-width</b></dt> 
<dd>Enable or disable (default) strict compliance with the standard rules for determining expression bit lengths. When disabled, the RHS of a parameter assignment is evaluated as a lossless expression, as is any expression containing an unsized constant number, and unsized constant numbers are not truncated to integer width.</dd> 
<dt><b>-gshared-loop-index<i>|</i>-gno-shared-loop-index</b></dt> 
<dd>Enable (default) or disable the exclusion of for-loop control variables from implicit event_expression lists. When enabled, if a for-loop control variable (loop index) is only used inside the for-loop statement, the compiler will not include it in an implicit event_expression list it calculates for that statement or any enclosing statement. This allows the same control variable to be used in multiple processes without risk of entering an infinite loop caused by each process triggering all other processes that use the same variable. For strict compliance with the standards, this behaviour should be disabled.</dd> 
<dt><b>-gicarus-misc<i>|</i>-gno-icarus-misc</b></dt> 
<dd>Enable (default) or disable support for miscellaneous Icarus Verilog extensions. This includes the binary bitwise NAND and NOR operators and allowing the binary arithmetic modulus operator to operate on real operands.</dd> 
<dt><b>-I<i>includedir</i></b></dt> 
<dd>Append directory <i>includedir</i> to list of directories searched for Verilog include files. The <b>-I</b> switch may be used many times to specify several directories to search, the directories are searched in the order they appear on the command line.</dd> 
<dt><b>-i</b></dt> 
<dd>Ignore missing modules. Normally it is an error if a module instantiation refers to an undefined module. This option causes the compiler to skip over that instantiation. It will also stop the compiler returning an error if there are no top level modules. This allows the compiler to be used to check incomplete designs for errors.</dd> 
<dt><b>-L<i>path</i></b></dt> 
<dd>This flag adds a directory to the path list used to locate VPI modules. The default path includes only the install directory for the system.vpi module, but this flag can add other directories. Multiple paths are allowed, and the paths will be searched in order.</dd> 
<dt><b>-l<i>file</i></b></dt> 
<dd>Add the specified file to the list of source files to be compiled, but mark it as a library file. All modules contained within that file will be treated as library modules, and only elaborated if they are instantiated by other modules in the design.</dd> 
<dt><b>-M<i>path</i></b></dt> 
<dd>This is equivalent to <b>-Mall=path</b>. Preserved for backwards compatibility.</dd> 
<dt><b>-M<i>mode=path</i></b></dt> 
<dd>Write into the file specified by path a list of files that contribute to the compilation of the design. If <b>mode</b> is <b>all</b> or <b>prefix</b>, this includes files that are included by include directives and files that are automatically loaded by library support as well as the files explicitly specified by the user. If <b>mode</b> is <b>include</b>, only files that are included by include directives are listed. If <b>mode</b> is <b>module</b>, only files that are specified by the user or that are automatically loaded by library support are listed. The output is one file name per line, with no leading or trailing space. If <b>mode</b> is <b>prefix</b>, files that are included by include directives are prefixed by &quot;I &quot; and other files are prefixed by &quot;M &quot;.</dd> 
<dt><b>-m<i>module</i></b></dt> 
<dd>Add this module to the list of VPI modules to be loaded by the simulation. Many modules can be specified, and all will be loaded, in the order specified. The system module is implicit and always included (and loaded last). <p>If the specified name includes at least one directory character, it is assumed to be prefixed by the path to the module, otherwise the module is searched for in the paths specified by preceding <b>-L</b> options, and if not found there, in the <i>iverilog</i> base directory.</p> </dd> 
<dt><b>-N<i>path</i></b></dt> 
<dd>This is used for debugging the compiler proper. Dump the final netlist form of the design to the specified file. It otherwise does not affect operation of the compiler. The dump happens after the design is elaborated and optimized.</dd> 
<dt><b>-o <i>filename</i></b></dt> 
<dd>Place output in the file <i>filename</i>. If no output file name is specified, <i>iverilog</i> uses the default name <b>a.out</b>.</dd> 
<dt><b>-p<i>flag=value</i></b></dt> 
<dd>Assign a value to a target specific flag. The <b>-p</b> switch may be used as often as necessary to specify all the desired flags. The flags that are used depend on the target that is selected, and are described in target specific documentation. Flags that are not used are ignored.</dd> 
<dt><b>-S</b></dt> 
<dd>Synthesize. Normally, if the target can accept behavioral descriptions the compiler will leave processes in behavioral form. The <b>-S</b> switch causes the compiler to perform synthesis even if it is not necessary for the target. If the target type is a netlist format, the <b>-S</b> switch is unnecessary and has no effect.</dd> 
<dt><b>-s <i>topmodule</i></b></dt> 
<dd>Specify the top level module to elaborate. Icarus Verilog will by default choose modules that are not instantiated in any other modules, but sometimes that is not sufficient, or instantiates too many modules. If the user specifies one or more root modules with <b>-s</b> flags, then they will be used as root modules instead.</dd> 
<dt><b>-T<i>min|typ|max</i></b></dt> 
<dd>Use this switch to select min, typ or max times from min:typ:max expressions. Normally, the compiler will simply use the typ value from these expressions (printing a warning for the first ten it finds) but this switch will tell the compiler explicitly which value to use. This will suppress the warning that the compiler is making a choice.</dd> 
<dt><b>-t<i>target</i></b></dt> 
<dd>Use this switch to specify the target output format. See the <b>TARGETS</b> section below for a list of valid output formats.</dd> 
<dt><b>-u</b></dt> 
<dd>Treat each source file as a separate compilation unit (as defined in SystemVerilog). If compiling for an <i>IEEE1364</i> generation, this will just reset all compiler directives (including macro definitions) before each new file is processed.</dd> 
<dt><b>-v</b></dt> 
<dd>Turn on verbose messages. This will print the command lines that are executed to perform the actual compilation, along with version information from the various components, as well as the version of the product as a whole. You will notice that the command lines include a reference to a key temporary file that passes information to the compiler proper. To keep that file from being deleted at the end of the process, provide a file name of your own in the environment variable <b>IVERILOG_ICONFIG</b>. <p>If the selected target is <i>vvp</i>, the <b>-v</b> switch is appended to the shebang line in the compiler output file, so directly executing the compiler output file will turn on verbose messages in <i>vvp</i>. This extra verbosity can be avoided by using the <i>vvp</i> command to indirectly execute the compiler output file.</p> </dd> 
<dt><b>-V</b></dt> 
<dd>Print the version of the compiler, and exit.</dd> 
<dt><b>-R</b></dt> 
<dd>Print the runtime paths of the compiler, and exit.</dd> 
<dt><b>-W<i>class</i></b></dt> 
<dd>Turn on different classes of warnings. See the <b>WARNING TYPES</b> section below for descriptions of the different warning groups. If multiple <b>-W</b> switches are used, the warning set is the union of all the requested classes.</dd> 
<dt><b>-y<i>libdir</i></b></dt> 
<dd>Append the directory to the library module search path. When the compiler finds an undefined module, it looks in these directories for files with the right name.</dd> 
<dt><b>-Y<i>suffix</i></b></dt> 
<dd>Add suffix to the list of accepted file name suffixes used when searching a library for cells. The list defaults to the single entry <i>.v</i>.  </dd>
</dl> <h2>MODULE LIBRARIES</h2>
<p>The Icarus Verilog compiler supports module libraries as directories that contain Verilog source files. During elaboration, the compiler notices the instantiation of undefined module types. If the user specifies library search directories, the compiler will search the directory for files with the name of the missing module type. If it finds such a file, it loads it as a Verilog source file, then tries again to elaborate the module.</p>
<p>Library module files should contain only a single module, but this is not a requirement. Library modules may reference other modules in the library or in the main design.</p>
 <h2>TARGETS</h2>
<p>The Icarus Verilog compiler supports a variety of targets, for different purposes, and the <b>-t</b> switch is used to select the desired target. The two fully supported targets are:</p>

<dl> 
<dt><b>null</b></dt> 
<dd>The null target causes no code to be generated. It is useful for checking the syntax of the Verilog source.</dd> 
<dt><b>vvp</b></dt> 
<dd>This is the default. The vvp target generates code for the vvp runtime. The output is a complete program that simulates the design but must be run by the <b>vvp</b> command. The -pfileline=1 option can be used to add procedural statement debugging opcodes to the generated code. These opcodes are also used to generate file and line information for procedural warning/error messages. To enable the debug command tracing us the trace command (trace on) from the vvp interactive prompt.  </dd>
</dl>
<p>For other available targets, see <b>&lt;https://steveicarus.github.io/iverilog/targets&gt;</b></p>
 <h2>WARNING TYPES</h2>
<p>These are the types of warnings that can be selected by the <b>-W</b> switch. All the warning types (other than <b>all</b>) can also be prefixed with <b>no-</b> to turn off that warning. This is most useful after a <b>-Wall</b> argument to suppress isolated warning types.</p>

<dl> 
<dt><b>all</b></dt> 
<dd>This enables the anachronisms, implicit, macro-replacement, portbind, select-range, timescale, and sensitivity-entire-array warning categories.  </dd> 
<dt><b>anachronisms</b></dt> 
<dd>This enables warnings for use of features that have been deprecated or removed in the selected generation of the Verilog language.  </dd> 
<dt><b>implicit</b></dt> 
<dd>This enables warnings for creation of implicit declarations. For example, if a scalar wire X is used but not declared in the Verilog source, this will print a warning at its first use.  </dd> 
<dt><b>macro-redefinition<i> | </i>macro-replacement</b></dt> 
<dd>This enables preprocessor warnings when a macro is being redefined. The first variant prints a warning any time a macro is redefined. The second variant only prints a warning if the macro text changes. Use <b>no-macro-redefinition</b> to turn off all warnings of this type.  </dd> 
<dt><b>portbind</b></dt> 
<dd>This enables warnings for ports of module instantiations that are not connected but probably should be. Dangling input ports, for example, will generate a warning.  </dd> 
<dt><b>select-range</b></dt> 
<dd>This enables warnings for constant out of bound selects. This includes partial or fully out of bound selects as well as a select containing a 'bx or 'bz in the index.  </dd> 
<dt><b>timescale</b></dt> 
<dd>This enables warnings for inconsistent use of the timescale directive. It detects if some modules have no timescale, or if modules inherit timescale from another file. Both probably mean that timescales are inconsistent, and simulation timing can be confusing and dependent on compilation order.  </dd> 
<dt><b>infloop</b></dt> 
<dd>This enables warnings for always statements that may have runtime infinite loops (has paths with no or zero delay). This class of warnings is not included in <b>-Wall</b> and hence does not have a <b>no-</b> variant. A fatal error message will always be printed when the compiler can determine that there will definitely be an infinite loop (all paths have no or zero delay). <p>When you suspect an always statement is producing a runtime infinite loop use this flag to find the always statements that need to have their logic verified. It is expected that many of the warnings will be false positives, since the code treats the value of all variables and signals as indeterminate.</p>  </dd> 
<dt><b>sensitivity-entire-vector</b></dt> 
<dd>This enables warnings for when a part select within an &quot;always @*&quot; statement results in the entire vector being added to the implicit sensitivity list. Although this behaviour is prescribed by the IEEE standard, it is not what might be expected and can have performance implications if the vector is large.  </dd> 
<dt><b>sensitivity-entire-array</b></dt> 
<dd>This enables warnings for when a word select within an &quot;always @*&quot; statement results in the entire array being added to the implicit sensitivity list. Although this behaviour is prescribed by the IEEE standard, it is not what might be expected and can have performance implications if the array is large.  </dd>
</dl> <h2>VPI MODULES</h2>
<p>If the source file name has a <b>.vpi</b> or <b>.vpl</b> suffix, then it is taken to be a VPI module. VPI modules supplied by the user are scanned to determine the return types of any system functions they provide. This is necessary because the compiler needs this information to elaborate expressions that contain these system functions. The module path/name is passed on to the target to allow the VPI module to be automatically loaded at the start of simulation.</p>
<p>VPI modules may also be supplied using the <b>-L</b> and <b>-m</b> options.</p>
 <h2>SYSTEM FUNCTION TABLE FILES [deprecated]</h2>
<p>If the source file name has a <b>.sft</b> suffix, then it is taken to be a system function table file. A system function table file is the old method used to describe to the compiler the return types for system functions. Users are encouraged to switch to the new method of simply supplying the VPI module.</p>
<p>The format of the table is ASCII, one function per line. Empty lines are ignored, and lines that start with the '<i>#</i>' character are comment lines. Each non-comment line starts with the function name, then the vpi type (i.e. vpiSysFuncReal). The following types are supported:</p>

<dl> 
<dt><b>vpiSysFuncReal</b></dt> 
<dd>The function returns a real/realtime value.  </dd> 
<dt><b>vpiSysFuncInt</b></dt> 
<dd>The function returns an integer.  </dd> 
<dt><b>vpiSysFuncSized &lt;wid&gt; &lt;signed|unsigned&gt;</b></dt> 
<dd>The function returns a vector with the given width, and is signed or unsigned according to the flag.  </dd> 
<dt><b>vpiSysFuncString</b></dt> 
<dd>The function returns a string. This is an Icarus-specific extension, not available in the VPI standard.  </dd>
</dl> <h2>COMMAND FILES</h2>
<p>The command file allows the user to place source file names and certain command line switches into a text file instead of on a long command line. Command files can include C or C++ style comments, as well as # comments, if the # starts the line.</p>

<dl> 
<dt><i>file name</i></dt> 
<dd>A simple file name or file path is taken to be the name of a Verilog source file. The path starts with the first non-white-space character. Variables are substituted in file names.  </dd> 
<dt><b>-c <i>cmdfile</i> -f <i>cmdfile</i></b></dt> 
<dd>A <b>-c</b> or <b>-f</b> token prefixes a command file, exactly like it does on the command line. The cmdfile may be on the same line or the next non-comment line.  </dd> 
<dt><b>-l <i>file</i> -v <i>file</i></b></dt> 
<dd>A <b>-l</b> token prefixes a library file in the command file, exactly like it does on the command line. The parameter to the <b>-l</b> flag may be on the same line or the next non-comment line. <b>-v</b> is an alias for <b>-l</b>, provided for compatibility with other simulators. <p>Variables in the <i>file</i> are substituted.</p>  </dd> 
<dt><b>-y <i>libdir</i></b></dt> 
<dd>A <b>-y</b> token prefixes a library directory in the command file, exactly like it does on the command line. The parameter to the <b>-y</b> flag may be on the same line or the next non-comment line. <p>Variables in the <i>libdir</i> are substituted.</p>  </dd> 
<dt><b>+incdir+<i>includedir</i></b></dt> 
<dd>The <b>+incdir+</b> token in command files gives directories to search for include files in much the same way that <b>-I</b> flags work on the command line. The difference is that multiple <i>+includedir</i> directories are valid parameters to a single <b>+incdir+</b> token, although you may also have multiple <b>+incdir+</b> lines. <p>Variables in the <i>includedir</i> are substituted.</p>  </dd> 
<dt><b>+libext+<i>ext</i></b></dt> 
<dd>The <b>+libext</b> token in command files lists file extensions to try when looking for a library file. This is useful in conjunction with <b>-y</b> flags to list suffixes to try in each directory before moving on to the next library directory.  </dd> 
<dt><b>+libdir+<i>dir</i></b></dt> 
<dd>This is another way to specify library directories. See the -y flag.  </dd> 
<dt><b>+libdir-nocase+<i>dir</i></b></dt> 
<dd>This is like the <b>+libdir</b> statement, but file names inside the directories declared here are case insensitive. The missing module name in a lookup need not match the file name case, as long as the letters are correct. For example, &quot;foo&quot; matches &quot;Foo.v&quot; but not &quot;bar.v&quot;.  </dd> 
<dt><b>+define+<i>NAME</i>=<i>value</i></b></dt> 
<dd>The <b>+define+</b> token is the same as the <b>-D</b> option on the command line. The value part of the token is optional.  </dd> 
<dt><b>+parameter+<i>NAME</i>=<i>value</i></b></dt> 
<dd>The <b>+parameter+</b> token is the same as the <b>-P</b> option on the command line.  </dd> 
<dt><b>+timescale+<i>value</i></b></dt> 
<dd>The <b>+timescale+</b> token is used to set the default timescale for the simulation. This is the time units and precision before any `timescale directive or after a `resetall directive. The default is 1s/1s.  </dd> 
<dt><b>+toupper-filename</b></dt> 
<dd>This token causes file names after this in the command file to be translated to uppercase. This helps with situations where a directory has passed through a DOS machine, and in the process the file names become munged.  </dd> 
<dt><b>+tolower-filename</b></dt> 
<dd>This is similar to the <b>+toupper-filename</b> hack described above.  </dd> 
<dt><b>+integer-width+<i>value</i></b></dt> 
<dd>This allows the programmer to select the width for integer variables in the Verilog source. The default is 32, the value can be any desired integer value.  </dd> 
<dt><b>+width-cap+<i>value</i></b></dt> 
<dd>This allows the programmer to select the width cap for unsized expressions. If the calculated width for an unsized expression exceeds this value, the compiler will issue a warning and limit the expression width to this value.  </dd>
</dl> <h2>VARIABLES IN COMMAND FILES</h2>
<p>In certain cases, iverilog supports variables in command files. These are strings of the form &quot;$(<i>varname</i>)&quot; or &quot;${<i>varname</i>}&quot;, where <i>varname</i> is the name of the environment variable to read. The entire string is replaced with the contents of that variable. Variables are only substituted in contexts that explicitly support them, including file and directory strings.</p>
<p>Variable values come from the operating system environment, and not from preprocessor defines elsewhere in the file or the command line.</p>
 <h2>PREDEFINED MACROS</h2>
<p>The following macros are predefined by the compiler:</p>
<dl> 
<dt><b>__ICARUS__ = 1</b></dt> 
<dd>This is always defined when compiling with Icarus Verilog.  </dd> 
<dt><b>__ICARUS_SYNTH__ = 1</b></dt> 
<dd>This is defined when synthesis is enabled.  </dd> 
<dt><b>__VAMS_ENABLE__ = 1</b></dt> 
<dd>This is defined when Verilog-AMS is enabled.  </dd>
</dl> <h2>ENVIRONMENT</h2>
<p><i>iverilog</i> also accepts some environment variables that control its behavior. These can be used to make semi-permanent changes.</p>

<dl> 
<dt><b>IVERILOG_ICONFIG=<i>file-name</i></b></dt> 
<dd>This sets the name used for the temporary file that passes parameters to the compiler proper, and prevents that file being deleted after the compiler has exited.  </dd> 
<dt><b>IVERILOG_VPI_MODULE_PATH=<i>/some/path:/some/other/path</i></b></dt> 
<dd>This adds additional components to the VPI module search path. Paths specified in this way are searched after paths specified with <b>-L</b>, but before the default search path. Multiple paths can be separated with colons (semicolons if using Windows).  </dd>
</dl> <h2>EXAMPLES</h2>
<p>These examples assume that you have a Verilog source file called hello.v in the current directory</p>
<p>To compile hello.v to an executable file called a.out:</p>
<p>	iverilog hello.v</p>
<p>To compile hello.v to an executable file called hello:</p>
<p>	iverilog -o hello hello.v</p>
<p>To compile and run explicitly using the vvp runtime:</p>
<p>	iverilog -ohello.vvp -tvvp hello.v</p>
 <h2>AUTHOR</h2>
<pre>Steve Williams (steve@icarus.com)
</pre> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-vvp/">vvp</a>(1)</p>
<p>Tips on using, debugging, and developing the compiler can be found at <b>&lt;https://steveicarus.github.io/iverilog/&gt;</b></p>
 <h2>COPYRIGHT</h2>
<pre>Copyright ©  2002-2026 Stephen Williams
This document can be freely redistributed according to the terms of the
GNU General Public License version 2.0</pre>
