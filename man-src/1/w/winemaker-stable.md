---
title: "winemaker-stable(1)"
name: "winemaker-stable"
section: "1"
letter: "w"
url: "/docs/linux/man/1-winemaker-stable/"
description: "winemaker – generate a build infrastructure for compiling Windows programs on Unix"
---

<p>winemaker – generate a build infrastructure for compiling Windows programs on Unix</p> <h2>SYNOPSIS</h2>
<pre><code>winemaker [ --nobanner ] [ --backup | --nobackup ] [ --nosource-fix ]
[ --lower-none | --lower-all | --lower-uppercase ]
[ --lower-include | --nolower-include ] [ --mfc | --nomfc ]
[ --guiexe | --windows | --cuiexe | --console | --dll | --lib ]
[ -Dmacro[=defn] ] [ -Idir ] [ -Pdir ] [ -idll ] [ -Ldir ] [ -llibrary ]
[ --nodlls ] [ --nomsvcrt ] [ --interactive ] [ --single-target name ]
[ --generated-files ] [ --nogenerated-files ]
[ --wine32 ]
work_directory | project_file | workspace_file</code></pre><h2>DESCRIPTION</h2>
<p><b>winemaker</b> is a perl script designed to help you bootstrap the process of converting your Windows sources to Winelib programs.</p>
<p>In order to do this <b>winemaker</b> can perform the following operations:</p>
<p>- rename your source files and directories to lowercase in the event they got all uppercased during the transfer.</p>
<p>- perform DOS to Unix (CRLF to LF) conversions.</p>
<p>- scan the include statements and resource file references to replace the backslashes with forward slashes.</p>
<p>- during the above step <b>winemaker</b> will also perform a case insensitive search of the referenced file in the include path and rewrite the include statement with the right case if necessary.</p>
<p>- <b>winemaker</b> will also check other more exotic issues like <i>#pragma pack</i> usage, use of <i>afxres.h</i> in non MFC projects, and more. Whenever it encounters something out of the ordinary, it will warn you about it.</p>
<p>- <b>winemaker</b> can also scan a complete directory tree at once, guess what are the executables and libraries you are trying to build, match them with source files, and generate the corresponding <i>Makefile</i>.</p>
<p>- finally <b>winemaker</b> will generate a global <i>Makefile</i> for normal use.</p>
<p>- <b>winemaker</b> knows about MFC-based project and will generate customized files.</p>
<p>- <b>winemaker</b> can read existing project files. It supports dsp, dsw, vcproj and sln files.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--nobanner</b></dt> 
<dd>Disable the printing of the banner.</dd> 
<dt><b>--backup</b></dt> 
<dd>Perform a backup of all the modified source files. This is the default.</dd> 
<dt><b>--nobackup</b></dt> 
<dd>Do not backup modified source files.</dd> 
<dt><b>--nosource-fix</b></dt> 
<dd>Do no try to fix the source files (e.g. DOS to Unix conversion). This prevents complaints if the files are readonly.</dd> 
<dt><b>--lower-all</b></dt> 
<dd>Rename all files and directories to lowercase.</dd> 
<dt><b>--lower-uppercase</b></dt> 
<dd>Only rename files and directories that have an all uppercase name. So <i>HELLO.C</i> would be renamed but not <i>World.c</i>.</dd> 
<dt><b>--lower-none</b></dt> 
<dd>Do not rename files and directories to lower case. Note that this does not prevent the renaming of a file if its extension cannot be handled as is, e.g. &quot;.Cxx&quot;. This is the default.</dd> 
<dt><b>--lower-include</b></dt> 
<dd>When the file corresponding to an include statement (or other form of file reference for resource files) cannot be found, convert that filename to lowercase. This is the default.</dd> 
<dt><b>--nolower-include</b></dt> 
<dd>Do not modify the include statement if the referenced file cannot be found.</dd> 
<dt><b>--guiexe </b>| <b>--windows</b></dt> 
<dd>Assume a graphical application when an executable target or a target of unknown type is found. This is the default.</dd> 
<dt><b>--cuiexe </b>| <b>--console</b></dt> 
<dd>Assume a console application when an executable target or a target of unknown type is found.</dd> 
<dt><b>--dll</b></dt> 
<dd>Assume a dll when a target of unknown type is found, i.e. when <b>winemaker</b> is unable to determine whether it is an executable, a dll, or a static library,</dd> 
<dt><b>--lib</b></dt> 
<dd>Assume a static library when a target of unknown type is found, i.e. when <b>winemaker</b> is unable to determine whether it is an executable, a dll, or a static library,</dd> 
<dt><b>--mfc</b></dt> 
<dd>Specify that the targets are MFC based. In such a case <b>winemaker</b> adapts the include and library paths accordingly, and links the target with the MFC library.</dd> 
<dt><b>--nomfc</b></dt> 
<dd>Specify that targets are not MFC-based. This option disables use of MFC libraries even if <b>winemaker</b> encounters files <i>stdafx.cpp</i> or <i>stdafx.h</i> that would cause it to enable MFC automatically if neither <b>--nomfc</b> nor <b>--mfc</b> was specified.</dd> 
<dt><b>-D</b><i>macro</i><b>[<b>=</b><i>defn</i>]</b></dt> 
<dd>Add the specified macro definition to the global list of macro definitions.</dd> 
<dt><b>-I</b><i>dir</i></dt> 
<dd>Append the specified directory to the global include path.</dd> 
<dt><b>-P</b><i>dir</i></dt> 
<dd>Append the specified directory to the global dll path.</dd> 
<dt><b>-i</b><i>dll</i></dt> 
<dd>Add the Winelib library to the global list of Winelib libraries to import.</dd> 
<dt><b>-L</b><i>dir</i></dt> 
<dd>Append the specified directory to the global library path.</dd> 
<dt><b>-l</b><i>library</i></dt> 
<dd>Add the specified library to the global list of libraries to link with.</dd> 
<dt><b>--nodlls</b></dt> 
<dd>Do not use the standard set of Winelib libraries for imports. That is, any DLL your code uses must be explicitly passed with <b>-i</b> options. The standard set of libraries is: <i>odbc32.dll</i>, <i>odbccp32.dll</i>, <i>ole32.dll</i>, <i>oleaut32.dll</i> and <i>winspool.drv</i>.</dd> 
<dt><b>--nomsvcrt</b></dt> 
<dd>Set some options to tell <b>winegcc</b> not to compile against msvcrt. Use this option if you have cpp-files that include <i>&lt;string&gt;</i>.</dd> 
<dt><b>--interactive</b></dt> 
<dd>Use interactive mode. In this mode <b>winemaker</b> will ask you to confirm the list of targets for each directory, and then to provide directory and target specific options.</dd> 
<dt><b>--single-target</b><i> name</i></dt> 
<dd>Specify that there is only one target, called <i>name</i>.</dd> 
<dt><b>--generated-files</b></dt> 
<dd>Generate the <i>Makefile</i>. This is the default.</dd> 
<dt><b>--nogenerated-files</b></dt> 
<dd>Do not generate the <i>Makefile</i>.</dd> 
<dt><b>--wine32</b></dt> 
<dd>Generate a 32-bit target. This is useful on wow64 systems. Without that option the default architecture is used.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>Here is a typical <b>winemaker</b> use:</p>
<p>$ winemaker --lower-uppercase -DSTRICT .</p>
<p>The above tells <b>winemaker</b> to scan the current directory and its subdirectories for source files. Whenever if finds a file or directory which name is all uppercase, it should rename it to lowercase. It should then fix all these source files for compilation with Winelib and generate <i>Makefile</i>s. The <b>-DSTRICT</b> specifies that the <b>STRICT</b> macro must be set when compiling these sources. Finally a <i>Makefile</i> will be created.</p>
<p>The next step would be:</p>
<p>$ make</p>
<p>If at this point you get compilation errors (which is quite likely for a reasonably sized project) then you should consult the Winelib User Guide to find tips on how to resolve them.</p>
<p>For an MFC-based project you would have to run the following commands instead:</p>
<p>$ winemaker --lower-uppercase --mfc . <br/> $ make</p>
<p>For an existing project-file you would have to run the following commands:</p>
<p>$ winemaker myproject.dsp <br/> $ make</p> <h2>TODO / BUGS</h2>
<p>In some cases you will have to edit the <i>Makefile</i> or source files manually.</p>
<p>Assuming that the windows executable/library is available, we could use <b>winedump</b> to determine what kind of executable it is (graphical or console), which libraries it is linked with, and which functions it exports (for libraries). We could then restore all these settings for the corresponding Winelib target.</p>
<p>Furthermore <b>winemaker</b> is not very good at finding the library containing the executable: it must either be in the current directory or in the <b>LD_LIBRARY_PATH</b>.</p>
<p><b>winemaker</b> does not support message files and the message compiler yet.</p>
<p>Bugs can be reported on the <a href="https://bugs.winehq.org"><b>Wine bug tracker</b></a>.</p> <h2>AUTHORS</h2>
<p>François Gouget for CodeWeavers <br/> Dimitrie O. Paun <br/> André Hentschel</p> <h2>AVAILABILITY</h2>
<p><b>winemaker</b> is part of the Wine distribution, which is available through WineHQ, the <a href="https://www.winehq.org/"><b>Wine development headquarters</b></a>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-wine/">wine</a></b>(1), <br/> <a href="https://www.winehq.org/help"><b>Wine documentation and support</b></a>.</p>
