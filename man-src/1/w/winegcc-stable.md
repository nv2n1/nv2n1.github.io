---
title: "winegcc-stable(1)"
name: "winegcc-stable"
section: "1"
letter: "w"
url: "/docs/linux/man/1-winegcc-stable/"
description: "winegcc – Wine C and C++ MinGW Compatible Compiler"
---

<p>winegcc – Wine C and C++ MinGW Compatible Compiler</p> <h2>SYNOPSIS</h2>
<pre><code>winegcc [options] infile...</code></pre><h2>DESCRIPTION</h2>
<p><b>winegcc</b> is a gcc wrapper which tries to provide a MinGW compatible compiler under Linux. This is most useful to Win32 developers who can simply take their MinGW code from Windows, and recompile it without modifications under Winelib on Linux. wineg++ accepts mostly the same options as winegcc.</p>
<p>The goal of winegcc is to be able to simply replace gcc/g++/windres with winegcc/wineg++/wrc in a MinGW Makefile, and just recompile the application using Winelib under Wine. While typically there are small adjustments that must be made to the application source code and/or Makefile, it is quite easy to do them in a fashion that is compatible between the MinGW and Wine environments.</p>
<p>This manual will document only the differences from gcc; please consult the gcc manual for more information on those options.</p> <h2>OPTIONS</h2>
<p><b>gcc options:</b> All gcc options are supported, and are passed along to the backend compiler.</p>
<dl> 
<dt><b>-b,--target </b><i>target</i></dt> 
<dd>Specify the target architecture triplet for cross-compiling. winegcc will then invoke <i>target</i>-gcc instead of gcc.</dd> 
<dt><b>--wine-objdir </b><i>dir</i></dt> 
<dd>Specify the Wine object directory. This is used when building Wine itself, to use the includes and libraries from inside the build tree.</dd> 
<dt><b>--winebuild </b><i>name</i></dt> 
<dd>Specifies the path and name of the <b>winebuild</b> binary that will be launched automatically by <b>winegcc</b>. If not set, <b>winegcc</b> will look for a file named <i>winebuild</i> in the path. This takes precedence over the <b>WINEBUILD</b> environment variable.</dd> 
<dt><b>-fno-short-wchar</b></dt> 
<dd>Override the underlying type for wchar_t to be the default for the target, instead of using short unsigned int, which is the default for Win32.</dd> 
<dt><b>-mconsole</b></dt> 
<dd>This option passes '--subsystem console' to winebuild, to build console applications. It is the default.</dd> 
<dt><b>-mno-cygwin</b></dt> 
<dd>Use Wine implementation of MSVCRT, instead of linking against the host system libc. This is necessary for the vast majority of Win32 applications, as they typically depend on various features of MSVCRT. This switch is also used by the MinGW compiler to link against MSVCRT on Windows, instead of linking against Cygwin libc. Sharing the syntax with MinGW makes it very easy to write Makefiles that work under Wine, MinGW+MSYS, or MinGW+Cygwin.</dd> 
<dt><b>-municode</b></dt> 
<dd>Set the default entry point of the application to be the Unicode <b>wmain()</b> instead of the standard <b>main()</b>.</dd> 
<dt><b>-mwindows</b></dt> 
<dd>This option adds -lgdi32, -lcomdlg32, and -lshell32 to the list of default libraries, and passes '--subsystem windows' to winebuild to build graphical applications.</dd> 
<dt><b>-nodefaultlibs</b></dt> 
<dd>Do not use the standard system libraries when linking. These include at a minimum -lkernel32, -luser32, -ladvapi32, and any default libraries used by the backend compiler. The -mwindows option augments the list of default libraries as described above.</dd> 
<dt><b>-nostartfiles</b></dt> 
<dd>Do not add the winecrt0 library when linking.</dd> 
<dt><b>-Wb,</b><i>option</i></dt> 
<dd>Pass an option to winebuild. If <i>option</i> contains commas, it is split into multiple options at the commas.</dd> 
<dt><b>-Wl,--out-implib,</b><i>lib.a</i></dt> 
<dd>When linking a dll, also create its corresponding import library.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>WINEBUILD</b></dt> 
<dd>Specifies the path and name of the <b>winebuild</b> binary that will be launched automatically by <b>winegcc</b>. If not set, <b>winegcc</b> will look for a file named <i>winebuild</i> in the path.</dd>
</dl> <h2>DEFINES</h2>
<p>winegcc defines __WINE__, for code that needs to know when it is being compiled under Wine. It also defines WIN32, _WIN32, __WIN32, __WIN32__, __WINNT, and __WINNT__ for compatibility with MinGW.</p> <h2>BUGS</h2>
<p>The dllimport/dllexport attributes are not supported at the moment, due to lack of support for these features in the ELF version of gcc.</p>
<p>Static linking is not currently supported against Wine DLLs. As a result, the -static, --static, and -Wl,-static options will generate an error.</p>
<p>Bugs can be reported on the <a href="https://bugs.winehq.org"><b>Wine bug tracker</b></a>.</p> <h2>AUTHORS</h2>
<p><b>winegcc</b> was written by Dimitrie O. Paun.</p> <h2>AVAILABILITY</h2>
<p><b>winegcc</b> is part of the Wine distribution, which is available through WineHQ, the <a href="https://www.winehq.org/"><b>Wine development headquarters</b></a>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-gcc/">gcc</a></b>(1), <b><a href="/docs/linux/man/1-winebuild/">winebuild</a></b>(1), <b><a href="/docs/linux/man/1-wrc/">wrc</a></b>(1), <b><a href="/docs/linux/man/1-wine/">wine</a></b>(1), <br/> <a href="https://www.winehq.org/help"><b>Wine documentation and support</b></a>.</p>
