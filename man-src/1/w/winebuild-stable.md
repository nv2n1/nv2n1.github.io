---
title: "winebuild-stable(1)"
name: "winebuild-stable"
section: "1"
letter: "w"
url: "/docs/linux/man/1-winebuild-stable/"
description: "winebuild – Wine dll builder"
---

<p>winebuild – Wine dll builder</p> <h2>SYNOPSIS</h2>
<pre><code>winebuild [options] [inputfile...]</code></pre><h2>DESCRIPTION</h2>
<p><b>winebuild</b> generates the assembly files that are necessary to build a Wine dll, which is basically a Win32 dll encapsulated inside a Unix library.</p>
<p><b>winebuild</b> has different modes, depending on what kind of file it is asked to generate. The mode is specified by one of the mode options specified below. In addition to the mode option, various other command-line option can be specified, as described in the <b>OPTIONS</b> section.</p> <h2>MODE OPTIONS</h2>
<p>You have to specify exactly one of the following options, depending on what you want winebuild to generate.</p>
<dl> 
<dt><b>--dll</b></dt> 
<dd>Build an assembly file from a .spec file (see <b>SPEC FILE SYNTAX</b> for details), or from a standard Windows .def file. The .spec/.def file is specified via the <b>-E</b> option. The resulting file must be assembled and linked to the other object files to build a working Wine dll. In this mode, the <i>input files</i> should be the list of all object files that will be linked into the final dll, to allow <b>winebuild</b> to get the list of all undefined symbols that need to be imported from other dlls.</dd> 
<dt><b>--exe</b></dt> 
<dd>Build an assembly file for an executable. This is basically the same as the <b>--dll</b> mode except that it doesn't require a .spec/.def file as input, since an executable need not export functions. Some executables however do export functions, and for those a .spec/.def file can be specified via the <b>-E</b> option. The executable is named from the .spec/.def file name if present, or explicitly through the <b>-F</b> option. The resulting file must be assembled and linked to the other object files to build a working Wine executable, and all the other object files must be listed as <i>input files.</i></dd> 
<dt><b>--def</b></dt> 
<dd>Build a .def file from a spec file. The .spec file is specified via the <b>-E</b> option. This is used when building dlls with a PE (Win32) compiler.</dd> 
<dt><b>--implib</b></dt> 
<dd>Build a .a import library from a spec file. The .spec file is specified via the <b>-E</b> option. If the output library name ends in .delay.a, a delayed import library is built.</dd> 
<dt><b>--staticlib</b></dt> 
<dd>Build a .a static library from object files.</dd> 
<dt><b>--resources</b></dt> 
<dd>Generate a .o file containing all the input resources. This is useful when building with a PE compiler, since the PE binutils cannot handle multiple resource files as input. For a standard Unix build, the resource files are automatically included when building the spec file, so there's no need for an intermediate .o file.</dd> 
<dt><b>--builtin</b></dt> 
<dd>Mark a PE module as a Wine builtin module, by adding the &quot;Wine builtin DLL&quot; signature string after the DOS header.</dd> 
<dt><b>--fixup-ctors</b></dt> 
<dd>Fixup constructors after a module has been built. This should be done on the final .so module if its code contains constructors, to ensure that Wine has a chance to initialize the module before the constructors are executed.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>--as-cmd=</b><i>as-command</i></dt> 
<dd>Specify the command to use to compile assembly files; the default is <b>as</b>.</dd> 
<dt><b>-b, --target=</b><i>cpu-manufacturer[<b>-</b><i>kernel</i>]<b>-</b><i>os</i></i></dt> 
<dd>Specify the target CPU and platform on which the generated code will be built. The target specification is in the standard autoconf format as returned by config.sub.</dd> 
<dt><b>-B </b><i>directory</i></dt> 
<dd>Add the directory to the search path for the various binutils tools like <b>as</b>, <b>nm</b> and <b>ld</b>.</dd> 
<dt><b>--cc-cmd=</b><i>cc-command</i></dt> 
<dd>Specify the C compiler to use to compile assembly files; the default is to instead use the assembler specified with <b>--as-cmd</b>.</dd> 
<dt><b>--data-only</b></dt> 
<dd>Build a module that contains only data and resources, and no executable code. With this option, <b>winebuild</b> directly outputs a PE file, instead of an assembly or object file.</dd> 
<dt><b>-d, --delay-lib=</b><i>name</i></dt> 
<dd>Set the delayed import mode for the specified library, which must be one of the libraries imported with the <b>-l</b> option. Delayed mode means that the library won't be loaded until a function imported from it is actually called.</dd> 
<dt><b>-D </b><i>symbol</i></dt> 
<dd>Ignored for compatibility with the C compiler.</dd> 
<dt><b>-e, --entry=</b><i>function</i></dt> 
<dd>Specify the module entry point function; if not specified, the default is <b>DllMain</b> for dlls, and <b>main</b> for executables (if the standard C <b>main</b> is not defined, <b>WinMain</b> is used instead). This is only valid for Win32 modules.</dd> 
<dt><b>-E, --export=</b><i>filename</i></dt> 
<dd>Specify a .spec file (see <b>SPEC FILE SYNTAX</b> for details), or a standard Windows .def file that defines the exports of the DLL or executable that is being built.</dd> 
<dt><b>--external-symbols</b></dt> 
<dd>Allow linking to external symbols directly from the spec file. Normally symbols exported by a dll have to be defined in the dll itself; this option makes it possible to use symbols defined in another Unix library (for symbols defined in another dll, a <i>forward</i> specification must be used instead).</dd> 
<dt><b>-f </b><i>option</i></dt> 
<dd>Specify a code generation option. Currently <b>-fPIC</b> and <b>-fasynchronous-unwind-tables</b> are supported. Other options are ignored for compatibility with the C compiler.</dd> 
<dt><b>--fake-module</b></dt> 
<dd>Create a fake PE module for a dll or exe, instead of the normal assembly or object file. The PE module contains the resources for the module, but no executable code.</dd> 
<dt><b>-F, --filename=</b><i>filename</i></dt> 
<dd>Set the file name of the module. The default is to use the base name of the spec file (without any extension).</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Display a usage message and exit.</dd> 
<dt><b>-H, --heap=</b><i>size</i></dt> 
<dd>Specify the size of the module local heap in bytes (only valid for Win16 modules); default is no local heap.</dd> 
<dt><b>-I </b><i>directory</i></dt> 
<dd>Ignored for compatibility with the C compiler.</dd> 
<dt><b>-k, --kill-at</b></dt> 
<dd>Remove the stdcall decorations from the symbol names in the generated .def file. Only meaningful in <b>--def</b> mode.</dd> 
<dt><b>-K </b><i>flags</i></dt> 
<dd>Ignored for compatibility with the C compiler.</dd> 
<dt><b>--large-address-aware</b></dt> 
<dd>Set a flag in the executable to notify the loader that this application supports address spaces larger than 2 gigabytes.</dd> 
<dt><b>--ld-cmd=</b><i>ld-command</i></dt> 
<dd>Specify the command to use to link the object files; the default is <b>ld</b>.</dd> 
<dt><b>-m16, -m32, -m64</b></dt> 
<dd>Generate respectively 16-bit, 32-bit or 64-bit code.</dd> 
<dt><b>-march=</b><i>option</i><b>, -mcpu=</b><i>option</i><b>, -mfpu=</b><i>option</i></dt> 
<dd>Set code generation options for the assembler.</dd> 
<dt><b>-mno-cygwin</b></dt> 
<dd>Build a library that uses the Windows runtime instead of the Unix C library.</dd> 
<dt><b>-M, --main-module=</b><i>module</i></dt> 
<dd>When building a 16-bit dll, set the name of its 32-bit counterpart to <i>module</i>. This is used to enforce that the load order for the 16-bit dll matches that of the 32-bit one.</dd> 
<dt><b>-N, --dll-name=</b><i>dllname</i></dt> 
<dd>Set the internal name of the module. It is only used in Win16 modules. The default is to use the base name of the spec file (without any extension). This is used for KERNEL, since it lives in KRNL386.EXE. It shouldn't be needed otherwise.</dd> 
<dt><b>--nm-cmd=</b><i>nm-command</i></dt> 
<dd>Specify the command to use to get the list of undefined symbols; the default is <b>nm</b>.</dd> 
<dt><b>--nxcompat=</b><i>yes|<i>no</i></i></dt> 
<dd>Specify whether the module is compatible with no-exec support. The default is yes.</dd> 
<dt><b>-o, --output=</b><i>file</i></dt> 
<dd>Set the name of the output file (default is standard output). If the output file name ends in .o, the text output is sent to a temporary file that is then assembled to produce the specified .o file.</dd> 
<dt><b>--prefer-native</b></dt> 
<dd>Specify that the native DLL should be preferred if available at run time. This can be used on modules that are mostly unimplemented.</dd> 
<dt><b>-r, --res=</b><i>rsrc.res</i></dt> 
<dd>Load resources from the specified binary resource file. The <i>rsrc.res</i> file can be produced from a source resource file with <b><a href="/docs/linux/man/1-wrc/">wrc</a></b>(1) (or with a Windows resource compiler). <br/> This option is only necessary for Win16 resource files, the Win32 ones can simply listed as <i>input files</i> and will automatically be handled correctly (though the <b>-r</b> option will also work for Win32 files).</dd> 
<dt><b>--safeseh</b></dt> 
<dd>Mark object files as SEH compatible.</dd> 
<dt><b>--save-temps</b></dt> 
<dd>Do not delete the various temporary files that <b>winebuild</b> generates.</dd> 
<dt><b>--subsystem=</b><i>subsystem[<b>:</b><i>major</i>[<b>.</b><i>minor</i>]]</i></dt> 
<dd>Set the subsystem of the executable, which can be one of the following: <br/> <b>console</b> for a command line executable, <br/> <b>windows</b> for a graphical executable, <br/> <b>native</b> for a native-mode dll, <br/> <b>wince</b> for a ce dll. <br/> The entry point of a command line executable is a normal C <b>main</b> function. A <b>wmain</b> function can be used instead if you need the argument array to use Unicode strings. A graphical executable has a <b>WinMain</b> entry point. <br/> Optionally a major and minor subsystem version can also be specified; the default subsystem version is 4.0.</dd> 
<dt><b>--syscall-table=</b><i>id</i></dt> 
<dd>Set the system call table id, between 0 and 3. The default is 0, the ntdll syscall table. Only useful in modules that define syscall entry points.</dd> 
<dt><b>-u, --undefined=</b><i>symbol</i></dt> 
<dd>Add <i>symbol</i> to the list of undefined symbols when invoking the linker. This makes it possible to force a specific module of a static library to be included when resolving imports.</dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>Display the various subcommands being invoked by <b>winebuild</b>.</dd> 
<dt><b>--version</b></dt> 
<dd>Display the program version and exit.</dd> 
<dt><b>-w, --warnings</b></dt> 
<dd>Turn on warnings.</dd> 
<dt><b>--without-dlltool</b></dt> 
<dd>Generate import library without using dlltool.</dd>
</dl> <h2>SPEC FILE SYNTAX</h2> <h3>General syntax</h3>
<p>A spec file should contain a list of ordinal declarations. The general syntax is the following:</p>
<p><i>ordinal functype</i> [<i>flags</i>] <i>exportname</i> <b>(</b> [<i>args...</i>]<i> <b>)</b></i><b> [</b><i><b>handler</b></i><b>]</b> <br/> <i>ordinal </i><b>variable</b> [<i>flags</i>] <i>exportname</i> <b>(</b> [<i>data...</i>]<i> <b>)</b></i> <br/> <i>ordinal </i><b>extern</b> [<i>flags</i>] <i>exportname</i> [<i>symbolname</i>] <br/> <i>ordinal </i><b>stub</b> [<i>flags</i>] <i>exportname</i> [ <b>(</b><i><b>args...</b></i><b></b><b>)</b> ] <br/> <i>ordinal </i><b>equate</b> [<i>flags</i>] <i>exportname data</i> <br/> <b># </b><i>comments</i></p>
<p>Declarations must fit on a single line, except if the end of line is escaped using a backslash character. The <b>#</b> character anywhere in a line causes the rest of the line to be ignored as a comment.</p>
<p><i>ordinal</i> specifies the ordinal number corresponding to the entry point, or '@' for automatic ordinal allocation (Win32 only).</p>
<p><i>flags</i> is a series of optional flags, preceded by a '-' character. The supported flags are:</p> <dl> 
<dt><b>-norelay</b></dt> 
<dd>The entry point is not displayed in relay debugging traces (Win32 only).</dd> 
<dt><b>-noname</b></dt> 
<dd>The entry point will be exported by ordinal instead of by name. The name is still available for importing.</dd> 
<dt><b>-ret16</b></dt> 
<dd>The function returns a 16-bit value (Win16 only).</dd> 
<dt><b>-ret64</b></dt> 
<dd>The function returns a 64-bit value (Win32 only).</dd> 
<dt><b>-register</b></dt> 
<dd>The function uses CPU register to pass arguments.</dd> 
<dt><b>-private</b></dt> 
<dd>The function cannot be imported from other dlls, it can only be accessed through GetProcAddress.</dd> 
<dt><b>-ordinal</b></dt> 
<dd>The entry point will be imported by ordinal instead of by name. The name is still exported.</dd> 
<dt><b>-thiscall</b></dt> 
<dd>The function uses the <i>thiscall</i> calling convention (first parameter in %ecx register on i386).</dd> 
<dt><b>-fastcall</b></dt> 
<dd>The function uses the <i>fastcall</i> calling convention (first two parameters in %ecx/%edx registers on i386).</dd> 
<dt><b>-syscall</b></dt> 
<dd>The function is an NT system call. A system call thunk will be generated, and the actual function will be called by the <i>__wine_syscall_dispatcher</i> function that will be generated on the Unix library side.</dd> 
<dt><b>-import</b></dt> 
<dd>The function is imported from another module. This can be used instead of a <i>forward</i> specification when an application expects to find the function's implementation inside the dll.</dd> 
<dt><b>-arch=[<b>!</b>]<i>cpu</i>[<b>,</b><i>cpu</i>]</b></dt> 
<dd>The entry point is only available on the specified CPU architecture(s). The names <b>win32</b> and <b>win64</b> match all 32-bit or 64-bit CPU architectures respectively. In 16-bit dlls, specifying <b>-arch=win32</b> causes the entry point to be exported from the 32-bit wrapper module. A CPU name can be prefixed with <b>!</b> to exclude only that specific architecture.</dd>
</dl> <h3>Function ordinals</h3>
<p>Syntax: <br/> <i>ordinal functype</i> [<i>flags</i>] <i>exportname</i> <b>(</b> [<i>args...</i>]<i> <b>)</b></i><b> [</b><i><b>handler</b></i><b>]</b></p>
<p>This declaration defines a function entry point. The prototype defined by <i>exportname</i> <b>(</b> [<i>args...</i>]<i> <b>)</b></i> <b>specifies the name available for dynamic linking and the format of the</b> <b>arguments. '@' can be used instead of</b> <i>exportname</i> for ordinal-only exports.</p>
<p><i>functype</i> should be one of:</p> <dl> 
<dt><b>stdcall</b></dt> 
<dd>for a normal Win32 function</dd> 
<dt><b>pascal</b></dt> 
<dd>for a normal Win16 function</dd> 
<dt><b>cdecl</b></dt> 
<dd>for a Win16 or Win32 function using the C calling convention</dd> 
<dt><b>varargs</b></dt> 
<dd>for a Win16 or Win32 function using the C calling convention with a variable number of arguments</dd>
</dl> <p><i>args</i> should be one or several of:</p> <dl> 
<dt><b>word</b></dt> 
<dd>(16-bit unsigned value)</dd> 
<dt><b>s_word</b></dt> 
<dd>(16-bit signed word)</dd> 
<dt><b>long</b></dt> 
<dd>(pointer-sized integer value)</dd> 
<dt><b>int64</b></dt> 
<dd>(64-bit integer value)</dd> 
<dt><b>int128</b></dt> 
<dd>(128-bit integer value)</dd> 
<dt><b>float</b></dt> 
<dd>(32-bit floating point value)</dd> 
<dt><b>double</b></dt> 
<dd>(64-bit floating point value)</dd> 
<dt><b>ptr</b></dt> 
<dd>(linear pointer)</dd> 
<dt><b>str</b></dt> 
<dd>(linear pointer to a null-terminated ASCII string)</dd> 
<dt><b>wstr</b></dt> 
<dd>(linear pointer to a null-terminated Unicode string)</dd> 
<dt><b>segptr</b></dt> 
<dd>(segmented pointer)</dd> 
<dt><b>segstr</b></dt> 
<dd>(segmented pointer to a null-terminated ASCII string).</dd>
</dl>
<p>Note: The 16-bit and segmented pointer types are only valid for Win16 functions.</p> <p><i>handler</i> is the name of the actual C function that will implement that entry point in 32-bit mode. The handler can also be specified as <i>dllname</i><b>.</b><i>function</i> to define a forwarded function (one whose implementation is in another dll). If <i>handler</i> is not specified, it is assumed to be identical to <i>exportname.</i></p>
<p>This first example defines an entry point for the 32-bit GetFocus() call:</p>
<dl> 
 
<dd>@ stdcall GetFocus() GetFocus</dd>
</dl>
<p>This second example defines an entry point for the 16-bit CreateWindow() call (the ordinal 100 is just an example); it also shows how long lines can be split using a backslash:</p>
<dl> 
 
<dd>100 pascal CreateWindow(ptr ptr long s_word s_word s_word \ <br/> s_word word word word ptr) WIN_CreateWindow</dd>
</dl>
<p>To declare a function using a variable number of arguments, specify the function as <b>varargs</b> and declare it in the C file with a '...' parameter for a Win32 function, or with an extra VA_LIST16 argument for a Win16 function. See the wsprintf* functions in user.exe.spec and user32.spec for an example.</p> <h3>Variable ordinals</h3>
<p>Syntax: <br/> <i>ordinal </i><b>variable</b> [<i>flags</i>] <i>exportname</i> <b>(</b> [<i>data...</i>]<i> <b>)</b></i></p>
<p>This declaration defines data storage as 32-bit words at the ordinal specified. <i>exportname</i> will be the name available for dynamic linking. <i>data</i> can be a decimal number or a hex number preceded by &quot;0x&quot;. The following example defines the variable VariableA at ordinal 2 and containing 4 ints:</p>
<dl> 
 
<dd>2 variable VariableA(-1 0xff 0 0)</dd>
</dl>
<p>This declaration only works in Win16 spec files. In Win32 you should use <b>extern</b> instead (see below).</p> <h3>Extern ordinals</h3>
<p>Syntax: <br/> <i>ordinal </i><b>extern</b> [<i>flags</i>] <i>exportname</i> [<i>symbolname</i>]</p>
<p>This declaration defines an entry that simply maps to a C symbol (variable or function). It only works in Win32 spec files. <i>exportname</i> will point to the symbol <i>symbolname</i> that must be defined in the C code. Alternatively, it can be of the form <i>dllname</i><b>.</b><i>symbolname</i> to define a forwarded symbol (one whose implementation is in another dll). If <i>symbolname</i> is not specified, it is assumed to be identical to <i>exportname.</i></p> <h3>Stub ordinals</h3>
<p>Syntax: <br/> <i>ordinal </i><b>stub</b> [<i>flags</i>] <i>exportname</i> [ <b>(</b><i><b>args...</b></i><b></b><b>)</b> ]</p>
<p>This declaration defines a stub function. It makes the name and ordinal available for dynamic linking, but will terminate execution with an error message if the function is ever called.</p> <h3>Equate ordinals</h3>
<p>Syntax: <br/> <i>ordinal </i><b>equate</b> [<i>flags</i>] <i>exportname data</i></p>
<p>This declaration defines an ordinal as an absolute value. <i>exportname</i> will be the name available for dynamic linking. <i>data</i> can be a decimal number or a hex number preceded by &quot;0x&quot;.</p> <h3>Api sets</h3>
<p>Syntax: <br/> <b>apiset </b><i>apiset_dll </i><b>= </b><i>target.dll [host.dll:target.dll]</i></p>
<p>This declaration defines that the <i>apiset_dll</i> (of the form api-ms-*) resolves to the <i>target</i> dll. Optionally other targets can be specified to resolve differently for specific host dlls. For example:</p>
<dl> 
 
<dd>api-ms-win-core-processenvironment-l1-1-0 = kernelbase.dll <br/> api-ms-win-core-processthreads-l1-1-0 = kernel32.dll \ <br/> kernel32.dll:kernelbase.dll</dd>
</dl>
<p>If apisets are defined, a corresponding .apiset section will be generated in the PE binary. This requires building the module with the --data-only option.</p> <h2>AUTHORS</h2>
<p><b>winebuild</b> has been worked on by many people over the years. The main authors are Robert J. Amstadt, Alexandre Julliard, Martin von Loewis, Ulrich Weigand and Eric Youngdale. Many other people have contributed new features and bug fixes. For a complete list, see the git commit logs.</p> <h2>BUGS</h2>
<p>It is not yet possible to use a PE-format dll in an import specification; only Wine dlls can be imported.</p>
<p>Bugs can be reported on the <a href="https://bugs.winehq.org"><b>Wine bug tracker</b></a>.</p> <h2>AVAILABILITY</h2>
<p><b>winebuild</b> is part of the Wine distribution, which is available through WineHQ, the <a href="https://www.winehq.org/"><b>Wine development headquarters</b></a>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-wine/">wine</a></b>(1), <b><a href="/docs/linux/man/1-winegcc/">winegcc</a></b>(1), <b><a href="/docs/linux/man/1-wrc/">wrc</a></b>(1), <br/> <a href="https://www.winehq.org/help"><b>Wine documentation and support</b></a>.</p>
