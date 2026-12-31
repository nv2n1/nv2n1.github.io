---

title: "thrift(1)"
name: "thrift"
section: "1"
letter: "t"
url: "/docs/linux/man/1-thrift/"
description: "thrift – code generator/compiler for Thrift IDL"
---

<p>thrift  - code generator/compiler for Thrift IDL</p> <h2>SYNOPSIS</h2>
<pre><code>thrift [options] source_file</code></pre><h2>DESCRIPTION</h2>
<p>Thrift is a framework for efficient serialization and RPC services. The <b>thrift</b> compiler accepts a source file containing definitions of Thrift structs and services, and generates the language-specific code to implement them.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-version</b></dt> 

</dl>
<p>print the compiler version and exit</p>
<dl> 
<dt><b>-o DIRECTORY</b></dt> 

</dl>
<p>Set the output directory for gen-* packages (default: current directory)</p>
<dl> 
<dt><b>-out DIRECTORY</b></dt> 

</dl>
<p>Set the ouput location for generated files. (no gen-* folder will be created)</p>
<dl> 
<dt><b>-I DIRECTORY</b></dt> 

</dl>
<p>Add a directory to the list of directories searched for include directives</p>
<dl> 
<dt><b>-nowarn</b></dt> 

</dl>
<p>Suppress all compiler warnings (BAD!)</p>
<dl> 
<dt><b>-strict</b></dt> 

</dl>
<p>Strict compiler warnings on</p>
<dl> 
<dt><b>-v[erbose]</b></dt> 

</dl>
<p>Verbose mode</p>
<dl> 
<dt><b>-r[ecurse]</b></dt> 

</dl>
<p>Also generate included files</p>
<dl> 
<dt><b>-debug</b></dt> 

</dl>
<p>Parse debug trace to stdout</p>
<dl> 
<dt><b>--gen STRING</b></dt> 

</dl>
<p>Generate code with a dynamically-registered generator. STRING has the form language[:key1=val1[,key2,[key3=val3]]]. Keys and values are options passed to the generator. Many options will not require values. For a complete list of supported generators, run <b>thrift</b> without arguments.</p> <h2>AUTHOR</h2>
<p>Thrift is a top-level project of the Apache Software Foundation, (see http://thrift.apache.org).</p>
<p>This manual page was written by Eric Evans &lt;eevans@debian.org&gt; for the Debian system (but may be used by others). Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 or any later version published by the Free Software Foundation.</p>
<p>On Debian systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL.</p>
