---

title: "luac(1)"
name: "luac"
section: "1"
letter: "l"
url: "/docs/linux/man/1-luac/"
description: "luac – Lua compiler"
---

<p>luac – Lua compiler</p> <h2>SYNOPSIS</h2>
<pre><code>luac [ options ] [ filenames ]</code></pre><h2>DESCRIPTION</h2>
<p><b>luac</b> is the Lua compiler. It translates programs written in the Lua programming language into binary files containing precompiled chunks that can be later loaded and executed.</p>
<p>The main advantages of precompiling chunks are: faster loading, protecting source code from accidental user changes, and off-line syntax checking. Precompiling does not imply faster execution because in Lua chunks are always compiled into bytecodes before being executed. <b>luac</b> simply allows those bytecodes to be saved in a file for later execution. Precompiled chunks are not necessarily smaller than the corresponding source. The main goal in precompiling is faster loading.</p>
<p>In the command line, you can mix text files containing Lua source and binary files containing precompiled chunks. <b>luac</b> produces a single output file containing the combined bytecodes for all files given. Executing the combined file is equivalent to executing the given files. By default, the output file is named <b>luac.out</b>, but you can change this with the <b>-o</b> option.</p>
<p>Precompiled chunks are <i>not</i> portable across different architectures. Moreover, the internal format of precompiled chunks is likely to change when a new version of Lua is released. Make sure you save the source files of all Lua programs that you precompile.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-l</b></dt> 
<dd>produce a listing of the compiled bytecode for Lua's virtual machine. Listing bytecodes is useful to learn about Lua's virtual machine. If no files are given, then <b>luac</b> loads <b>luac.out</b> and lists its contents. Use <b>-l -l</b> for a full listing.</dd> 
<dt><b>-o</b><i> file</i></dt> 
<dd>output to <i>file</i>, instead of the default <b>luac.out</b>. (You can use <b>'-'</b> for standard output, but not on platforms that open standard output in text mode.) The output file may be one of the given files because all files are loaded before the output file is written. Be careful not to overwrite precious files.</dd> 
<dt><b>-p</b></dt> 
<dd>load files but do not generate any output file. Used mainly for syntax checking and for testing precompiled chunks: corrupted files will probably generate errors when loaded. If no files are given, then <b>luac</b> loads <b>luac.out</b> and tests its contents. No messages are displayed if the file loads without errors.</dd> 
<dt><b>-s</b></dt> 
<dd>strip debug information before writing the output file. This saves some space in very large chunks, but if errors occur when running a stripped chunk, then the error messages may not contain the full information they usually do. In particular, line numbers and names of local variables are lost.</dd> 
<dt><b>-v</b></dt> 
<dd>show version information.</dd> 
<dt><b>--</b></dt> 
<dd>stop handling options.</dd> 
<dt><b>-</b></dt> 
<dd>stop handling options and process standard input.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-lua/">lua</a></b>(1) <br/> The documentation at lua.org.</p> <h2>DIAGNOSTICS</h2>
<p>Error messages should be self explanatory.</p> <h2>AUTHORS</h2>
<p>R. Ierusalimschy, L. H. de Figueiredo, W. Celes</p>
