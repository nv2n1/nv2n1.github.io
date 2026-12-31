---

title: "txtconv(1)"
name: "txtconv"
section: "1"
letter: "t"
url: "/docs/linux/man/1-txtconv/"
description: "txtconv – A tool to apply TECkit mappings to convert the encoding of a plain text file"
---

<p>txtconv – A tool to apply TECkit mappings to convert the encoding of a plain text file</p> <h2>SYNOPSIS</h2>
<pre><code>txtconv -i inFile -o outFile [-t tecFile] [-r] [-if inForm] [-of outForm] [-nobom] [-nf[cd]] [-u n]</code></pre><h2>OPTIONS</h2>
<p><b>Required arguments:</b></p>
<dl> 
<dt><b>-i</b> &lt;file&gt;</dt> 
<dd>input file</dd> 
<dt><b>-o</b> &lt;file&gt;</dt> 
<dd>output file</dd>
</dl>
<p><b>Optional arguments:</b></p>
<dl> 
<dt><b>-t</b> &lt;file&gt;</dt> 
<dd>compiled TECkit mapping (.tec) file</dd> 
<dt><b>-r</b></dt> 
<dd>reverse (RHS-&gt;LHS, or Unicode-&gt;Byte) mapping</dd> 
<dt><b>-if</b> &lt;form&gt;</dt> 
<dd>input encoding form</dd> 
<dt><b>-of</b> &lt;form&gt;</dt> 
<dd>output encoding form</dd> 
<dt><b>-nobom</b></dt> 
<dd>don't write a BOM to Unicode output</dd> 
<dt><b>-nf[cd]</b></dt> 
<dd>apply NFC or NFD normalization to Unicode output</dd> 
<dt><b>-u</b> &lt;n&gt;</dt> 
<dd>handling of unmappable input:</dd>
<dd>• 0 = use replacement character</dd> 
 
<dd>• 1 = use replacement but generate warning</dd> 
 
<dd>• 2 = stop conversion</dd></dl>
<p><b>Encoding forms:</b></p>
<dl> 
 
<dd>bytes utf8 utf16be utf16le utf16 utf32be utf32le utf32</dd>
</dl> <h2>Further Information</h2>
<p>For further information see the document TECkit_Tools.pdf. On a Debian system, this can be found in /usr/share/doc/teckit.</p>
