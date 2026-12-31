---
title: "uildumpsymboltable(3)"
name: "uildumpsymboltable"
section: "3"
letter: "u"
url: "/docs/linux/man/3-uildumpsymboltable/"
description: "UilDumpSymbolTable – Dumps the contents of a named UIL symbol table to standard output \"UilDumpSymbolTable\" \"uil functions\" \"UilDumpSymbolTable\""
---

<p><b>UilDumpSymbolTable</b> – Dumps the contents of a named UIL symbol table to standard output &quot;UilDumpSymbolTable&quot; &quot;uil functions&quot; &quot;UilDumpSymbolTable&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;uil/UilDef.h&gt;
void UilDumpSymbolTable(
sym_entry_type *root_ptr);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>UilDumpSymbolTable</b> function dumps the contents of a UIL symbol table pointer to standard output.</p>
<dl> 
<dt><i>root_ptr</i></dt> 
<dd>Specifies a pointer to the the symbol table root entry. This value can be taken from the <b>parse_tree_root</b> part of the <b>Uil_compile_desc_type</b> data structure returned by <b>Uil</b>.</dd>
</dl>
<p>By following the link from the root entry, you can traverse the entire parse tree. Symbol table entries are in the following format:</p>
<p><b>hex.address</b> <b>symbol.type</b> <b>symbol.data</b> <b>prev.source.position</b> <b>source.position</b> <b>modification.record</b></p>
<p>where:</p>
<dl> 
<dt><b>hex.address</b></dt> 
<dd>Specifies the hexadecimal address of this entry in the symbol table.</dd> 
<dt><b>symbol.type</b></dt> 
<dd>Specifies the type of this symbol table entry. Some possible types are <i>root</i>, <i>module</i>, <i>value</i>, <i>procedure</i>, and <i>widget</i>.</dd> 
<dt><b>symbol.data</b></dt> 
<dd>Specifies data for the symbol table entry. The data varies with the type of the entry. Often it contains pointers to other symbol table entries, or the actual data for the data type.</dd> 
<dt><b>prev.source.position</b></dt> 
<dd>Specifies the end point in the source code for the previous source item.</dd> 
<dt><b>source.position</b></dt> 
<dd>Specifies the range of positions in the source code for this symbol.</dd>
</dl>
<p>The exact data structures for each symbol type are defined in the include file <b>UilSymDef.h</b>. Note that this file is automatically included when an application includes the file <b>UilDef.h</b>.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-uil/">Uil</a></b>(3)</p>
