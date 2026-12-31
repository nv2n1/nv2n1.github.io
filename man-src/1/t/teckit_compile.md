---

title: "teckit_compile(1)"
name: "teckit_compile"
section: "1"
letter: "t"
url: "/docs/linux/man/1-teckit_compile/"
description: "teckit_compile – manual page for command line error at --version"
---

<p>teckit_compile – manual page for command line error at --version</p> <h2>SYNOPSIS</h2>
<pre><code>teckit_compile [-u] [-x] [-z] mapping_description [-o compiled_table]</code></pre><h2>OPTIONS</h2>
<p>Required argument:</p>
<dl> 
 
<dd><b>source</b> mapping description (.map) file</dd>
</dl>
<p>Optional arguments:</p>
<dl> 
<dt><b><b>-o</b></b>file</dt> 
<dd>output compiled table (.tec) file (&quot;-&quot; for stdout)</dd> 
<dt><b><b>-u</b></b></dt> 
<dd>read source text as UTF8 even if no BOM found</dd> 
<dt><b><b>-x</b></b></dt> 
<dd>generate XML representation rather than compiled table</dd> 
<dt><b><b>-z</b></b></dt> 
<dd>generate uncompressed table format</dd>
</dl> <h2>Further Information</h2>
<p>For further information see the document TECkit_Tools.pdf. A description of the mapping description language used by the compiler, with examples, is found in TECkit_Language.pdf. On a Debian system, these can be found in /usr/share/doc/teckit.</p>
