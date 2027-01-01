---
title: "x86_64-w64-mingw32ucrt-widl(1)"
name: "x86_64-w64-mingw32ucrt-widl"
section: "1"
letter: "x"
url: "/docs/linux/man/1-x86_64-w64-mingw32ucrt-widl/"
description: "widl – Wine Interface Definition Language (IDL) compiler"
---

<p>widl – Wine Interface Definition Language (IDL) compiler</p> <h2>SYNOPSIS</h2>
<pre><code>x86_64-w64-mingw32ucrt-widl [options] IDL_file
x86_64-w64-mingw32ucrt-widl [options] --dlldata-only name1 [name2...]</code></pre><h2>DESCRIPTION</h2>
<p>When no options are used the program will generate a header file, and possibly client and server stubs, proxy and dlldata files, a typelib, and a UUID file, depending on the contents of the IDL file. If any of the options <b>-c</b>, <b>-h</b>, <b>-p</b>, <b>-s</b>, <b>-t</b>, <b>-u</b> or <b>--local-stubs</b> is given, <b>widl</b> will only generate the requested files, and no others. When run with <b>--dlldata-only</b>, widl will only generate a dlldata file, and it will contain a list of the names passed as arguments. Usually the way this file is updated is that each time <b>widl</b> is run, it reads any existing dlldata file, and if necessary regenerates it with the same list of names, but with the present proxy file included.</p>
<p>When run without any arguments, <b>widl</b> will print a help message.</p> <h2>OPTIONS</h2>
<p><b>General options:</b></p>
<dl> 
<dt><b>-V</b></dt> 
<dd>Print version number and exit.</dd> 
<dt><b>-o, --output=</b><i>name</i></dt> 
<dd>Set the name of the output file. When generating multiple output files, this sets only the base name of the file; the respective output files are then named <i>name</i>.h, <i>name</i>_p.c, etc.</dd> 
<dt><b>-b </b><i>cpu-manufacturer</i>[<b>-</b><i>kernel</i>]<b>-</b><i>os</i></dt> 
<dd>Set the target architecture when cross-compiling. The target specification is in the standard autoconf format as returned by <b>config.sub</b>.</dd>
</dl>
<p><b>Header options:</b></p>
<dl> 
<dt><b>-h</b></dt> 
<dd>Generate header files. The default output filename is <i>infile</i><b>.h</b>.</dd> 
<dt><b>--oldnames</b></dt> 
<dd>Use old naming conventions.</dd>
</dl>
<p><b>Type library options:</b></p>
<dl> 
<dt><b>-t</b></dt> 
<dd>Generate a type library. The default output filename is <i>infile</i><b>.tlb</b>. If the output file name ends in <b>.res</b>, a binary resource file containing the type library is generated instead.</dd> 
<dt><b>-m32, -m64</b></dt> 
<dd>Generate a Win32 or Win64 type library respectively.</dd>
</dl>
<p><b>UUID file options:</b></p>
<dl> 
<dt><b>-u</b></dt> 
<dd>Generate a UUID file. The default output filename is <i>infile</i><b>_i.c</b>.</dd>
</dl>
<p><b>Proxy/stub generation options:</b></p>
<dl> 
<dt><b>-c</b></dt> 
<dd>Generate a client stub file. The default output filename is <i>infile</i><b>_c.c</b>.</dd> 
<dt><b>-Os</b></dt> 
<dd>Generate inline stubs.</dd> 
<dt><b>-Oi</b></dt> 
<dd>Generate old-style interpreted stubs.</dd> 
<dt><b>-Oif, -Oic, -Oicf</b></dt> 
<dd>Generate new-style fully interpreted stubs.</dd> 
<dt><b>-p</b></dt> 
<dd>Generate a proxy. The default output filename is <i>infile</i><b>_p.c</b>.</dd> 
<dt><b>--prefix-all=</b><i>prefix</i></dt> 
<dd>Prefix to put on the name of both client and server stubs.</dd> 
<dt><b>--prefix-client=</b><i>prefix</i></dt> 
<dd>Prefix to put on the name of client stubs.</dd> 
<dt><b>--prefix-server=</b><i>prefix</i></dt> 
<dd>Prefix to put on the name of server stubs.</dd> 
<dt><b>-s</b></dt> 
<dd>Generate a server stub file. The default output filename is <i>infile</i><b>_s.c</b>.</dd> 
<dt><b>--win32</b>, <b>--win64</b></dt> 
<dd>Only generate 32-bit or 64-bit code respectively (the default is to generate both 32-bit and 64-bit versions into the same destination file).</dd> 
<dt><b>--rt</b></dt> 
<dd>Enable additional language extensions for IDL to support WinRT.</dd>
</dl>
<p><b>Registration script options:</b></p>
<dl> 
<dt><b>-r</b></dt> 
<dd>Generate a registration script. The default output filename is <i>infile</i><b>_r.rgs</b>. If the output file name ends in <b>.res</b>, a binary resource file containing the script is generated instead.</dd>
</dl>
<p><b>Dlldata file options:</b></p>
<dl> 
<dt><b>--dlldata-only</b><i> name1 </i>[<i>name2</i>...]</dt> 
<dd>Regenerate the dlldata file from scratch using the specified proxy names. The default output filename is <b>dlldata.c</b>.</dd>
</dl>
<p><b>Preprocessor options:</b></p>
<dl> 
<dt><b>-I </b><i>path</i></dt> 
<dd>Add a header search directory to path. Multiple search directories are allowed.</dd> 
<dt><b>-D </b><i>id</i>[<b>=</b><i>val</i>]</dt> 
<dd>Define preprocessor macro <i>id</i> with value <i>val</i>.</dd> 
<dt><b>-E</b></dt> 
<dd>Preprocess only.</dd> 
<dt><b>-N</b></dt> 
<dd>Do not preprocess input.</dd>
</dl>
<p><b>Debug options:</b></p>
<dl> 
<dt><b>-W</b></dt> 
<dd>Enable pedantic warnings.</dd> 
<dt><b>-d </b><i>n</i></dt> 
<dd>Set debug level to the non negative integer <i>n</i>. If prefixed with <b>0x</b>, it will be interpreted as an hexadecimal number. For the meaning of values, see the <b>DEBUG</b> section.</dd>
</dl>
<p><b>Miscellaneous options:</b></p>
<dl> 
<dt><b>-app_config</b></dt> 
<dd>Ignored, present for midl compatibility.</dd> 
<dt><b>--local-stubs=</b><i>file</i></dt> 
<dd>Generate empty stubs for call_as/local methods in an object interface and write them to <i>file</i>.</dd>
</dl> <h2>DEBUG</h2>
<p>Debug level <i>n</i> is a bitmask with the following meaning: <br/> * 0x01 Tell which resource is parsed (verbose mode) <br/> * 0x02 Dump internal structures <br/> * 0x04 Create a parser trace (yydebug=1) <br/> * 0x08 Preprocessor messages <br/> * 0x10 Preprocessor lex messages <br/> * 0x20 Preprocessor yacc trace</p> <h2>BUGS</h2>
<p>Bugs can be reported on the <a href="http://bugs.winehq.org"><b>Wine bug tracker</b></a>.</p> <h2>AUTHORS</h2>
<p><b>widl</b> was originally written by Ove Kåven. It has been improved by Rob Shearman, Dan Hipschman, and others. For a complete list, see the git commit logs. This man page was originally written by Hannu Valtonen and then updated by Dan Hipschman.</p> <h2>AVAILABILITY</h2>
<p><b>widl</b> is part of the Wine distribution, which is available through WineHQ, the <a href="http://www.winehq.org/"><b>Wine development headquarters</b></a>.</p> <h2>SEE ALSO</h2>
<p><a href="http://www.winehq.org/help"><b>Wine documentation and support</b></a>.</p>
