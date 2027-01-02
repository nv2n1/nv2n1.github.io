---
title: "Devel::MAT(3)"
name: "devel-mat"
section: "3"
letter: "d"
url: "/docs/linux/man/3-devel-mat/"
description: "\"Devel::MAT\" – Perl Memory Analysis Tool"
---

<p>&quot;Devel::MAT&quot; – Perl Memory Analysis Tool</p> <h2>USER GUIDE</h2>
<p><b>NEW USERS:</b></p>
<p>If you are new to the &quot;Devel::MAT&quot; set of tools, this is probably not the document you want to start with. If you are interested in using &quot;Devel::MAT&quot; to help diagnose memory-related problems in a <i>perl</i> program you instead want to read the user guide, at Devel::MAT::UserGuide.</p>
<p>If you are writing tooling modules to extend the abilities of &quot;Devel::MAT&quot; then this may indeed by the document for you; read on...</p> <h2>DESCRIPTION</h2>
<p>A &quot;Devel::MAT&quot; instance loads a heapdump file, and provides a container to store analysis tools to work on it. Tools may be provided that conform to the Devel::MAT::Tool API, which can help analyse the data and interact with the explorer user interface by using the methods in the Devel::MAT::UI package.</p> <h3>File Format</h3>
<p>The dump file format is still under development, so at present no guarantees are made on whether files can be loaded over mismatching versions of &quot;Devel::MAT&quot;. However, as of version 0.11 the format should be more extensible, allowing new SV fields to be added without breaking loading - older tools will ignore new fields and newer tools will just load undef for fields absent in older files. As the distribution approaches maturity the format will be made more stable.</p> <h2>CONSTRUCTOR</h2> <h3>load</h3>
<pre>   $pmat = Devel::MAT-&gt;load( $path, %args );
</pre>
<p>Loads a heap dump file from the given path, and returns a new &quot;Devel::MAT&quot; instance wrapping it.</p> <h2>METHODS</h2> <h3>dumpfile</h3>
<pre>   $df = $pmat-&gt;dumpfile;
</pre>
<p>Returns the underlying Devel::MAT::Dumpfile instance backing this analysis object.</p> <h3>available_tools</h3>
<pre>   @tools = $pmat-&gt;available_tools;
</pre>
<p>Lists the Devel::MAT::Tool classes that are installed and available.</p> <h3>load_tool</h3>
<pre>   $tool = $pmat-&gt;load_tool( $name );
</pre>
<p>Loads the named Devel::MAT::Tool class.</p> <h3>has_tool</h3>
<pre>   $bool = $pmat-&gt;has_tool( $name );
</pre>
<p>Returns true if the named tool is already loaded.</p> <h3>run_command</h3>
<pre>   $pmat-&gt;run_command( $inv );
</pre>
<p>Runs a tool command given by the Commandable::Invocation instance.</p> <h3>inref_graph</h3>
<pre>   $node = $pmat-&gt;inref_graph( $sv, %opts );
</pre>
<p>Traces the tree of inrefs from $sv back towards the known roots, returning a Devel::MAT::Graph node object representing it, within a graph of reverse references back to the known roots.</p>
<p>This method will load Devel::MAT::Tool::Inrefs if it isn't yet loaded.</p>
<p>The following named options are recognised:</p>
<dl> 
<dt>depth =&gt; INT</dt> 
<dd>If specified, stop recursing after the specified count. A depth of 1 will only include immediately referring SVs, 2 will print the referrers of those, etc. Nodes with inrefs that were trimmed because of this limit will appear to be roots with a special name of &quot;EDEPTH&quot;.</dd> 
<dt>strong =&gt; BOOL</dt> 
 
<dt>direct =&gt; BOOL</dt> 
<dd>Specifies the type of inrefs followed. By default all inrefs are followed. Passing &quot;strong&quot; will follow only strong direct inrefs. Passing &quot;direct&quot; will follow only direct inrefs.</dd> 
<dt>elide =&gt; BOOL</dt> 
<dd>If true, attempt to neaten up the output by skipping over certain structures. <p>REF()-type SVs will be skipped to their referrant.</p> <p>Members of the symbol table will be printed as being a 'root' element of the given symbol name.</p> <p>&quot;PAD&quot;s and &quot;PADLIST&quot;s will be skipped to their referring &quot;CODE&quot;, giving shorter output for lexical variables.</p> </dd>
</dl> <h3>find_symbol</h3>
<pre>   $sv = $pmat-&gt;find_symbol( $name );
</pre>
<p>Attempts to walk the symbol table looking for a symbol of the given name, which must include the sigil.</p>

<pre>   $Package::Name::symbol_name =&gt; to return a SCALAR SV
   @Package::Name::symbol_name =&gt; to return an ARRAY SV
   %Package::Name::symbol_name =&gt; to return a HASH SV
   &amp;Package::Name::symbol_name =&gt; to return a CODE SV
</pre> <h3>find_glob</h3>
<pre>   $gv = $pmat-&gt;find_glob( $name );
</pre>
<p>Attempts to walk the symbol table looking for a symbol of the given name, returning the &quot;GLOB&quot; object if found.</p> <h3>find_stash</h3>
<pre>   $stash = $pmat-&gt;find_stash( $name );
</pre>
<p>Attempts to walk the symbol table looking for a stash of the given name.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
