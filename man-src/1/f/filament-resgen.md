---
title: "filament-resgen(1)"
name: "filament-resgen"
section: "1"
letter: "f"
url: "/docs/linux/man/1-filament-resgen/"
description: "filament-resgen – filament material tools"
---

<p>filament-resgen – filament material tools</p> <h2>DESCRIPTION</h2>
<p>filament-resgen aggregates a sequence of binary blobs, each of which becomes a &quot;resource&quot; whose id is the basename of the input file. It produces the following set of files:</p>
<dl> 
 
<dd>resources.h ......... declares sizes and offsets for each resource resources.S ......... small assembly file with incbin directive and rodata section resources.apple.S ... ditto but with different rodata name and underscore prefixes resources.bin ....... the aggregated binary blob that the incbin refers to</dd>
</dl> <h3>Usage:</h3>
<dl> 
 
<dd>filament-resgen [options] &lt;input_file_0&gt; &lt;input_file_1&gt; ...</dd>
</dl> <h2>OPTIONS</h2>
<p><b>--help</b>, <b>-h</b></p>
<dl> 
 
<dd>Print this message</dd>
</dl>
<p><b>--license</b>, <b>-L</b></p>
<dl> 
 
<dd>Print copyright and license information</dd>
</dl>
<p><b>--package</b>=<i>string</i>, <b>-p</b> string</p>
<dl> 
 
<dd>Name of the resource package (defaults to &quot;resources&quot;) This is used to generate filenames and symbol prefixes</dd>
</dl>
<p><b>--deploy</b>=<i>dir</i>, <b>-x</b> dir (defaults to &quot;.&quot;)</p>
<dl> 
 
<dd>Generate everything needed for deployment into &lt;dir&gt;</dd>
</dl>
<p><b>--keep</b>, <b>-k</b></p>
<dl> 
 
<dd>Keep file extensions when generating symbols</dd>
</dl>
<p><b>--text</b>, <b>-t</b></p>
<dl> 
 
<dd>Append a null terminator to each data blob</dd>
</dl>
<p><b>--cfile</b>, <b>-c</b></p>
<dl> 
 
<dd>Generate xxd-style C file (useful for WebAssembly)</dd>
</dl>
<p><b>--json</b>, <b>-j</b></p>
<dl> 
 
<dd>Embed a JSON string in the output that provides a summary of all resource sizes and names. Useful for size analysis.</dd>
</dl>
<p><b>--quiet</b>, <b>-q</b></p>
<dl> 
 
<dd>Suppress console output</dd>
</dl>
<p><b>--help</b>, <b>-h</b></p>
<dl> 
 
<dd>Print this message</dd>
</dl>
<p><b>--license</b>, <b>-L</b></p>
<dl> 
 
<dd>Print copyright and license information</dd>
</dl>
<p><b>--package</b>=<i>string</i>, <b>-p</b> string</p>
<dl> 
 
<dd>Name of the resource package (defaults to &quot;resources&quot;) This is used to generate filenames and symbol prefixes</dd>
</dl>
<p><b>--deploy</b>=<i>dir</i>, <b>-x</b> dir (defaults to &quot;.&quot;)</p>
<dl> 
 
<dd>Generate everything needed for deployment into &lt;dir&gt;</dd>
</dl>
<p><b>--keep</b>, <b>-k</b></p>
<dl> 
 
<dd>Keep file extensions when generating symbols</dd>
</dl>
<p><b>--text</b>, <b>-t</b></p>
<dl> 
 
<dd>Append a null terminator to each data blob</dd>
</dl>
<p><b>--cfile</b>, <b>-c</b></p>
<dl> 
 
<dd>Generate xxd-style C file (useful for WebAssembly)</dd>
</dl>
<p><b>--json</b>, <b>-j</b></p>
<dl> 
 
<dd>Embed a JSON string in the output that provides a summary of all resource sizes and names. Useful for size analysis.</dd>
</dl>
<p><b>--quiet</b>, <b>-q</b></p>
<dl> 
 
<dd>Suppress console output</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
 
<dd>resgen -cp textures jungle.png beach.png &gt; Generated files: textures.h, textures.S, textures.apple.S, textures.bin, textures.c &gt; Generated symbols: TEXTURES_JUNGLE_DATA, TEXTURES_JUNGLE_SIZE,</dd> 
 
<dd>TEXTURES_BEACH_DATA, TEXTURES_BEACH_SIZE</dd>
</dl>
<p>resgen aggregates a sequence of binary blobs, each of which becomes a &quot;resource&quot; whose id is the basename of the input file. It produces the following set of files:</p>
<dl> 
 
<dd>resources.h ......... declares sizes and offsets for each resource resources.S ......... small assembly file with incbin directive and rodata section resources.apple.S ... ditto but with different rodata name and underscore prefixes resources.bin ....... the aggregated binary blob that the incbin refers to</dd>
</dl> <h3>Usage:</h3>
<dl> 
 
<dd>resgen [options] &lt;input_file_0&gt; &lt;input_file_1&gt; ...</dd> 
 
<dd>resgen -cp textures jungle.png beach.png &gt; Generated files: textures.h, textures.S, textures.apple.S, textures.bin, textures.c &gt; Generated symbols: TEXTURES_JUNGLE_DATA, TEXTURES_JUNGLE_SIZE,</dd> 
 
<dd>TEXTURES_BEACH_DATA, TEXTURES_BEACH_SIZE</dd>
</dl>
