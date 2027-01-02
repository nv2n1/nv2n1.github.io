---
title: "wrc-stable(1)"
name: "wrc-stable"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wrc-stable/"
description: "wrc – Wine Resource Compiler"
---

<p>wrc – Wine Resource Compiler</p> <h2>SYNOPSIS</h2>
<pre><code>wrc [options] [inputfile...]</code></pre><h2>DESCRIPTION</h2>
<p><b>wrc</b> compiles resources from <i>inputfile</i> into win16 and win32 compatible binary format.</p>
<p>The source file is preprocessed with a builtin ANSI-C compatible preprocessor before the resources are compiled. See <b>PREPROCESSOR</b> below.</p>
<p><b>wrc</b> takes a series of <i>inputfile</i> as argument. The resources are read from standard input if no inputfile is given. If the output file is not specified with <b>-o</b>, then <b>wrc</b> will write the output to <i>inputfile.res</i> with <i>.rc</i> stripped, or to <i>wrc.tab.res</i> if no inputfile was given.</p> <h2>OPTIONS</h2>
<dl> 
<dt><i><b>-D</b>, <b>--define</b>=<i>id</i>[<b>=</b><i>val</i>]</i></dt> 
<dd>Define preprocessor identifier <i>id</i> to (optionally) value <i>val</i>. See also <b>PREPROCESSOR</b> below.</dd> 
<dt><i><b>--debug</b>=<i>nn</i></i></dt> 
<dd>Set debug level to <i>nn</i>. The value is a bitmask consisting of 1=verbose, 2=dump internals, 4=resource parser trace, 8=preprocessor messages, 16=preprocessor scanner and 32=preprocessor parser trace.</dd> 
<dt><i><b>-E</b></i></dt> 
<dd>Preprocess only. The output is written to standard output if no outputfile was selected. The output is compatible with what gcc would generate.</dd> 
<dt><i><b>-h</b>, <b>--help</b></i></dt> 
<dd>Prints a summary message and exits.</dd> 
<dt><i><b>-i</b>, <b>--input</b>=<i>file</i></i></dt> 
<dd>The name of the input file. If this option is not used, then <b>wrc</b> will use the first non-option argument as the input file name. If there are no non-option arguments, then <b>wrc</b> will read from standard input.</dd> 
<dt><i><b>-I</b>, <b>--include-dir</b>=<i>path</i></i></dt> 
<dd>Add <i>path</i> to the list of directories to search for includes. It is allowed to specify <b>-I</b> multiple times. Include files are searched in the order in which the <b>-I</b> options were specified. <br/> The search is compatible with gcc, in which '&lt;&gt;' quoted filenames are searched exclusively via the <b>-I</b> set path, whereas the '&quot;&quot;' quoted filenames are first tried to be opened in the current directory. Also resource statements with file references are located in the same way.</dd> 
<dt><i><b>-J</b>, <b>--input-format</b>=<i>format</i></i></dt> 
<dd>Sets the input format. Valid options are 'rc' or 'rc16'. Setting the input to 'rc16' disables the recognition of win32 keywords.</dd> 
<dt><i><b>-l</b>, <b>--language</b>=<i>lang</i></i></dt> 
<dd>Set default language to <i>lang</i>. Default is the neutral language 0 (i.e. &quot;LANGUAGE 0, 0&quot;).</dd> 
<dt><b>-m16, -m32, -m64</b></dt> 
<dd>Generate resources for 16-bit, 32-bit or 64-bit platforms respectively. The only difference between 32-bit and 64-bit is whether the _WIN64 preprocessor symbol is defined.</dd> 
<dt><i><b>--nls-dir=</b><i>dir</i></i></dt> 
<dd>Specify the directory to search for the NLS files containing the codepage mapping tables.</dd> 
<dt><i><b>--nostdinc</b></i></dt> 
<dd>Do not search the standard include path, look for include files only in the directories explicitly specified with the <b>-I</b> option.</dd> 
<dt><i><b>--no-use-temp-file</b></i></dt> 
<dd>Ignored for compatibility with <i>windres</i>.</dd> 
<dt><i><b>-o</b>, <b>-fo</b>, <b>--output</b>=<i>file</i></i></dt> 
<dd>Write output to <i>file</i>. Default is <b>inputfile.res</b> with <b>.rc</b> stripped or <b>wrc.tab.res</b> if input is read from standard input.</dd> 
<dt><i><b>-O</b>, <b>--output-format</b>=<i>format</i></i></dt> 
<dd>Sets the output format. The supported formats are <b>po</b>, <b>pot</b>, <b>res</b>, and <b>res16</b>. If this option is not specified, the format defaults to <b>res</b>. <br/> In <b>po</b> mode, if an output file name is specified it must match a known language name, like <b>en_US.po</b>; only resources for the specified language are output. If no output file name is specified, a separate <i>.po</i> file is created for every language encountered in the input.</dd> 
<dt><i><b>--pedantic</b></i></dt> 
<dd>Enable pedantic warnings. Notably redefinition of #define statements can be discovered with this option.</dd> 
<dt><i><b>--po-dir=</b><i>dir</i></i></dt> 
<dd>Enable the generation of resource translations based on mo files loaded from the specified directory. That directory must follow the gettext convention, in particular it must contain one <i>.mo</i> file for each language, and a LINGUAS file listing the available languages.</dd> 
<dt><i><b>-r</b></i></dt> 
<dd>Ignored for compatibility with <i>rc</i>.</dd> 
<dt><i><b>--preprocessor</b>=<i>program</i></i></dt> 
<dd>This option may be used to specify the preprocessor to use, including any leading arguments. If not specified, <b>wrc</b> uses its builtin processor. To disable preprocessing, use <b>--preprocessor=cat</b>.</dd> 
<dt><i><b>--sysroot=</b><i>dir</i></i></dt> 
<dd>Prefix the standard include paths with <i>dir</i>.</dd> 
<dt><i><b>--utf8</b>, <b>-u</b></i></dt> 
<dd>Set the default codepage of the input file to UTF-8.</dd> 
<dt><i><b>-U</b>, <b>--undefine</b>=<i>id</i></i></dt> 
<dd>Undefine preprocessor identifier <i>id</i>. Please note that only macros defined up to this point are undefined by this command. However, these include the special macros defined automatically by <i>wrc</i>. See also <b>PREPROCESSOR</b> below.</dd> 
<dt><i><b>--use-temp-file</b></i></dt> 
<dd>Ignored for compatibility with <i>windres</i>.</dd> 
<dt><i><b>-v</b>, <b>--verbose</b></i></dt> 
<dd>Turns on verbose mode (equivalent to <b>-d 1</b>).</dd> 
<dt><i><b>--version</b></i></dt> 
<dd>Print version and exit.</dd>
</dl> <h2>PREPROCESSOR</h2>
<p>The preprocessor is ANSI-C compatible with some of the extensions of the gcc preprocessor.</p>
<p>The preprocessor recognizes these directives: #include, #define (both simple and macro), #undef, #if, #ifdef, #ifndef, #elif, #else, #endif, #error, #warning, #line, # (both null- and line-directive), #pragma (ignored), #ident (ignored).</p>
<p>The preprocessor sets by default several defines: <br/> - RC_INVOKED set to 1 <br/> - __WRC__ Major version of wrc <br/> - __WRC_MINOR__ Minor version of wrc <br/> - __WRC_PATCHLEVEL__ Patch level</p>
<p>Win32 compilation mode also sets _WIN32 to 1.</p>
<p>Special macros __FILE__, __LINE__, __TIME__ and __DATE__ are also recognized and expand to their respective equivalent.</p> <h2>LANGUAGE SUPPORT</h2>
<p>Language, version and characteristics can be bound to all resource types that have inline data, such as RCDATA. This is an extension to Microsoft's resource compiler, which lacks this support completely. Only VERSIONINFO cannot have version and characteristics attached, but languages are propagated properly if you declare it correctly before the VERSIONINFO resource starts.</p>
<p>Example:</p>

<pre>1 RCDATA DISCARDABLE
LANGUAGE 1, 0
VERSION 312
CHARACTERISTICS 876
{
	1, 2, 3, 4, 5, &quot;and whatever more data you want&quot;
	'00 01 02 03 04 05 06 07 08'
}</pre> <h2>AUTHORS</h2>
<p><b>wrc</b> was written by Bertho A. Stultiens and is a nearly complete rewrite of the first wine resource compiler (1994) by Martin von Loewis. Additional resource types were contributed by Ulrich Czekalla and Albert den Haan. Many cleanups by Dimitrie O. Paun in 2002-2003. Bugfixes have been contributed by many Wine developers.</p> <h2>BUGS</h2>
<p>- The preprocessor recognizes variable argument macros, but does not expand them correctly. <br/> - Error reporting should be more precise, as currently the column and line number reported are those of the next token. <br/> - Default memory options should differ between win16 and win32.</p>
<p>There is no support for: <br/> - RT_DLGINCLUDE, RT_VXD, RT_PLUGPLAY and RT_HTML (unknown format) <br/> - PUSHBOX control is unsupported due to lack of original functionality.</p>
<p>Fonts are parsed and generated, but there is no support for the generation of the FONTDIR yet. The user must supply the FONTDIR resource in the source to match the FONT resources.</p>
<p>Bugs can be reported on the <a href="https://bugs.winehq.org"><b>Wine bug tracker</b></a>.</p> <h2>AVAILABILITY</h2>
<p><b>wrc</b> is part of the Wine distribution, which is available through WineHQ, the <a href="https://www.winehq.org/"><b>Wine development headquarters</b></a>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-wine/">wine</a></b>(1), <br/> <a href="https://www.winehq.org/help"><b>Wine documentation and support</b></a>.</p>
