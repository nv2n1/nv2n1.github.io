---
title: "rafind2(1)"
name: "rafind2"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rafind2/"
description: "rafind2 – advanced command-line byte pattern search in files"
---

<p><code>rafind2</code> – advanced command-line byte pattern search in files</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>rafind2</code></td> <td>[<code>-mBXnzZhqv</code>] [<code>-a</code> <var>align</var>] [<code>-b</code> <var>size</var>] [<code>-f</code> <var>from</var>] [<code>-t</code> <var>to</var>] [<code>-[e|s|S]</code> <var>str</var>] [<code>-x</code> <var>hex</var>] [<code>-E</code>] [<code>-F</code> <var>file</var>] [<code>-g</code>] [<code>-i</code>] [<code>-I</code> <var>str</var>] [<code>-j</code>] [<code>-L</code>] [<code>-M</code> <var>str</var>] [<code>-R</code> <var>str</var>] [<code>-r</code>] [<code>-c</code>] [<code>-V</code> <var>s:num</var> | <var>s:num1,num2</var>] <var>-|file|dir ...</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>A versatile utility for searching byte patterns in files, supporting alignment, offset ranges, string and hexadecimal queries, and customizable output formats.</p>
<p>The following options are available:</p>
<dl> 
<dt><code>-a</code> <var>align</var></dt> 
<dd>Only accept aligned hits</dd> 
<dt><code>-b</code> <var>size</var></dt> 
<dd>Set block size</dd> 
<dt><code>-B</code></dt> 
<dd>Use big endian instead of little endian (See -V)</dd> 
<dt><code>-c</code></dt> 
<dd>Disable colorful output (mainly for for -X)</dd> 
<dt><code>-e</code> <var>regex</var></dt> 
<dd>Search for regex matches (can be used multiple times)</dd> 
<dt><code>-E</code></dt> 
<dd>Perform a search using an esil expression</dd> 
<dt><code>-f</code> <var>from</var></dt> 
<dd>Start searching from address 'from'</dd> 
<dt><code>-F</code> <var>file</var></dt> 
<dd>Read the contents of the file and use it as keyword</dd> 
<dt><code>-g</code></dt> 
<dd>Insert the replacement and resize the file (only with -R)</dd> 
<dt><code>-h</code></dt> 
<dd>Show help message</dd> 
<dt><code>-i</code></dt> 
<dd>Identify filetype (r2 -nqcpm file)</dd> 
<dt><code>-I</code> <var>str</var></dt> 
<dd>Filter files by rbin info (arch/type/bits/...) before searching</dd> 
<dt><code>-j</code></dt> 
<dd>Output in JSON</dd> 
<dt><code>-L</code></dt> 
<dd>List all IO plugins (same as r2 for now)</dd> 
<dt><code>-m</code></dt> 
<dd>Magic search, file-type carver</dd> 
<dt><code>-M</code> <var>str</var></dt> 
<dd>Set a binary mask to be applied on keywords</dd> 
<dt><code>-R</code> <var>str</var></dt> 
<dd>Replace each hit with the given string (prefix with h: hex, w: wide, s: string)</dd> 
<dt><code>-n</code></dt> 
<dd>Do not stop on read errors</dd> 
<dt><code>-r</code></dt> 
<dd>Print using radare commands</dd> 
<dt><code>-s</code> <var>str</var></dt> 
<dd>Search for a string (more than one string can be passed)</dd> 
<dt><code>-S</code> <var>str</var></dt> 
<dd>Search for a wide string (more than one string can be passed)</dd> 
<dt><code>-t</code> <var>to</var></dt> 
<dd>Stop search at address 'to'</dd> 
<dt><code>-q</code></dt> 
<dd>Quiet mode: fewer output do not show headings or filenames</dd> 
<dt><code>-v</code></dt> 
<dd>Show version information</dd> 
<dt><code>-V</code> <var>s:num</var> | <var>s:num1,num2</var></dt> 
<dd>Search for a value or range in the specified endian (-V 4:123 or -V 4:100,200)</dd> 
<dt><code>-x</code> <var>hex</var></dt> 
<dd>Search for hexpair string (909090) with optional nibble mask using dots (41.42) (can be used multiple times)</dd> 
<dt><code>-X</code></dt> 
<dd>Show hexdump of search results</dd> 
<dt><code>-z</code></dt> 
<dd>Search for zero-terminated strings</dd> 
<dt><code>-Z</code></dt> 
<dd>Show string found on each search hit</dd>
</dl> <h2>ENVIRONMENT</h2>
<p>rafind2 does not use any environment variables.</p> <h2>EXAMPLES</h2>
<p>Search for a specific string in a file:</p> <pre>$ rafind2 -s &quot;search_string&quot; file.txt</pre> <p>Search for a hex pattern in all the files from directory:</p> <pre>$ rafind2 -x &quot;909090&quot; directory_path</pre> <p>Search for hex pattern with nibble mask (dot masks single nibble):</p> <pre>$ rafind2 -x &quot;41.42&quot; file.bin</pre> <p>Identify the file type:</p> <pre>$ rafind2 -i binary_file</pre> <p>Search for the little endian 123 stored in a 4-byte word:</p> <pre>$ rafind2 -V 4:123 file.bin</pre> <p>Search for a range of values (100-200) in a 4-byte word:</p> <pre>$ rafind2 -V 4:100,200 file.bin</pre> <p>Search for zero-terminated strings and show each string found:</p> <pre>$ rafind2 -zZ file.bin</pre> <p>Search using regex pattern:</p> <pre>$ rafind2 -e &quot;password|passwd&quot; file.txt</pre> <p>Show hexdump of search results:</p> <pre>$ rafind2 -X -s &quot;hello&quot; file.bin</pre> <p>Replace string hits in a file:</p> <pre>$ rafind2 -s &quot;old&quot; -R &quot;new&quot; file.bin</pre> <h2>SEE ALSO</h2>
<p>radare2(1)</p> <h2>AUTHORS</h2>
<p>pancake &lt;pancake@nopcode.org&gt;</p>
