---
title: "rasign2(1)"
name: "rasign2"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rasign2/"
description: "rasign2 – radare2 signature management tool"
---

<p><code>rasign2</code> – radare2 signature management tool</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>rasign2</code></td> <td>[<code>-afjhqrvSm</code>] [<code>-A</code> [AAA]] [<code>-i</code> <var>script.r2</var>] [<code>-o</code> <var>sigs.sdb</var>] [<code>-s</code> <var>signspace</var>] [<code>-c</code>] [<var>file</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>Generates, dumps, and manages zignature scripts for function identification and cataloging. Zignatures are Radare2 scripts that capture metadata associated with function signatures.</p>
<p>Supports interpretation of FLIRT '.sig' files, execution of zignature scripts, and exporting signatures in various formats.</p> <h2>OPTIONS</h2>
<dl> 
<dt><code>-a</code></dt> 
<dd>Make signatures from all .o files in the provided .a file</dd> 
<dt><code>-A</code> [AAA]</dt> 
<dd>Same as r2 -A, the more 'A's the more analysis is performed</dd> 
<dt><code>-f</code></dt> 
<dd>Interpret the file as a FLIRT .sig file and dump signatures</dd> 
<dt><code>-h</code></dt> 
<dd>Show help menu</dd> 
<dt><code>-j</code></dt> 
<dd>Show signatures in json</dd> 
<dt><code>-i</code> <var>script.r2</var></dt> 
<dd>Execute this script in the r2 instance</dd> 
<dt><code>-o</code> <var>sigs.sdb</var></dt> 
<dd>Add signatures to file, create if it does not exist</dd> 
<dt><code>-q</code></dt> 
<dd>Quiet mode</dd> 
<dt><code>-r</code></dt> 
<dd>Show output in radare commands</dd> 
<dt><code>-S</code></dt> 
<dd>Perform operation on sdb signature file ('-o -' to save to same file)</dd> 
<dt><code>-s</code> <var>signspace</var></dt> 
<dd>Save all signatures under this signspace</dd> 
<dt><code>-c</code></dt> 
<dd>Add collision signatures before writing file</dd> 
<dt><code>-v</code></dt> 
<dd>Show version information</dd> 
<dt><code>-m</code></dt> 
<dd>Merge/overwrite signatures with same name</dd>
</dl> <h2>ENVIRONMENT</h2>
<p>rasign2 does not use any environment variables.</p> <h2>EXAMPLES</h2>
<p>Generate signatures from a library file:</p>
<p> <br/> $ rasign2 -o libc.sdb libc.so.6</p>
<p>Perform deep analysis before generating signatures:</p>
<p> <br/> $ rasign2 -AA -o enhanced_libc.sdb libc.so.6</p>
<p>Output signatures in JSON format:</p>
<p> <br/> $ rasign2 -j input_file</p>
<p>Show signatures as radare2 commands:</p>
<p> <br/> $ rasign2 -r input_file</p>
<p>Merge new signatures into an existing file:</p>
<p> <br/> $ rasign2 -m -o existing.sdb new_binary</p>
<p>Extract signatures from a FLIRT .sig file:</p>
<p> <br/> $ rasign2 -f flirt_signatures.sig</p> <h2>THE Z COMMAND IN RADARE2</h2>
<p>The 'z' command in radare2 is dedicated to the management of binary signatures, known as zignatures. Here are the key subcommands:</p>
<dl> 
<dt><code>z</code></dt> 
<dd>Show zignatures</dd> 
<dt><code>z.</code></dt> 
<dd>Find matching zignatures in current offset</dd> 
<dt><code>zb</code></dt> 
<dd>Search for best match</dd> 
<dt><code>zd</code></dt> 
<dd>Diff current function and signature</dd> 
<dt><code>z*</code></dt> 
<dd>Show zignatures in radare format</dd> 
<dt><code>zo</code></dt> 
<dd>Manage zignature files</dd> 
<dt><code>zf</code></dt> 
<dd>Manage FLIRT signatures</dd> 
<dt><code>z/</code></dt> 
<dd>Search zignatures</dd> 
<dt><code>zc</code></dt> 
<dd>Compare current zignspace zignatures</dd> 
<dt><code>zs</code></dt> 
<dd>Manage zignspaces</dd> 
<dt><code>zi</code></dt> 
<dd>Show zignatures matching information</dd>
</dl>
<p>These commands facilitate a robust workflow for binary analysis, enabling the identification of known functions and comparing binary similarities.</p> <h2>SUPPORTED ZIGNATURE METRICS</h2>
<p>Zignatures in radare2 can be created with various metrics:</p>
<dl> 
<dt><code>a</code></dt> 
<dd>Bytes pattern (masked)</dd> 
<dt><code>b</code></dt> 
<dd>Raw bytes pattern</dd> 
<dt><code>c</code></dt> 
<dd>Base64 comment</dd> 
<dt><code>n</code></dt> 
<dd>Real function name</dd> 
<dt><code>g</code></dt> 
<dd>Graph metrics (complexity, edges, basic blocks)</dd> 
<dt><code>o</code></dt> 
<dd>Original offset</dd> 
<dt><code>r</code></dt> 
<dd>References</dd> 
<dt><code>x</code></dt> 
<dd>Cross references</dd> 
<dt><code>h</code></dt> 
<dd>Basic block hashes</dd> 
<dt><code>v</code></dt> 
<dd>Variables and arguments</dd>
</dl> <h2>SEE ALSO</h2>
<p>radare2(1)</p> <h2>AUTHORS</h2>
<p>pancake &lt;pancake@nopcode.org&gt;</p>
