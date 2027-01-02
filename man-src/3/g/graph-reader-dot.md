---
title: "Graph::Reader::Dot(3)"
name: "graph-reader-dot"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graph-reader-dot/"
description: "Graph::Reader::Dot – class for reading a Graph instance from Dot format"
---

<p>Graph::Reader::Dot – class for reading a Graph instance from Dot format</p> <h2>SYNOPSIS</h2>
<pre><code>    use Graph::Reader::Dot;
    use Graph;
    $reader = Graph::Reader::Dot-&gt;new();
    $graph = $reader-&gt;read_graph('mygraph.dot');</code></pre><h2>DESCRIPTION</h2>
<p><b>Graph::Reader::Dot</b> is a class for reading in a directed graph in the file format used by the <i>dot</i> tool (part of the AT+T graphviz package).</p>
<p><b>Graph::Reader::Dot</b> is a subclass of <b>Graph::Reader</b>, which defines the generic interface for Graph reader classes.</p> <h2>METHODS AND CONFIGURATION</h2> <h3>&quot;new()&quot;</h3>
<p>Constructor - generate a new reader instance.</p>

<pre>    $reader = Graph::Reader::Dot-&gt;new();
</pre>
<p>This doesn't take any arguments.</p> <h3>&quot;read_graph()&quot;</h3>
<p>Read a graph from a file:</p>

<pre>    $graph = $reader-&gt;read_graph( $file );
</pre>
<p>The $file argument can be either a filename or a filehandle of a previously opened file.</p> <h3>$Graph::Reader::Dot::UseNodeAttr</h3>
<p>Controls, if implicit node attributes given by the dot directive &quot;node[]&quot; will be merged into (new) nodes. Setting it to 0 or &quot;undef&quot; (default) will not disable this feature. Setting it to any other value will enable this feature.</p> <h3>$Graph::Reader::Dot::UseEdgeAttr</h3>
<p>Controls, if implicit edge attributes given by the dot directive &quot;edge[]&quot; will be merged into edges. Setting it to 0 or &quot;undef&quot; (default) will not disable this feature. Setting it to any other value will enable this feature.</p> <h2>RESTRICTIONS</h2>
<ul> <li>Default (graph) attributes in subgraphs (i.e. inside &quot;{}&quot;) are not processed.</li> <li>Sub nodes as used by dot's &quot;record&quot; node shape are supported.</li> <li>Undirected graphs will be treated as directed graphs. This means that the &quot;--&quot; edge operator works as the &quot;-&gt;&quot; edge operator.</li> <li>Be aware that you are loosing scope information on writing back the graph.</li> <li>Multiple &quot;node[]&quot; or &quot;edge[]&quot; statements in the same scope are not correctly supported.</li>
</ul> <h2>SEE ALSO</h2>
<dl> 
<dt>http://www.graphviz.org/</dt> 
<dd>The home page for the AT+T graphviz toolkit that includes the dot tool.</dd> 
<dt>Graph::Reader</dt> 
<dd>The base class for <b>Graph::Reader::Dot</b>.</dd> 
<dt>Graph::Writer::Dot</dt> 
<dd>Used to serialise a Graph instance in Dot format.</dd> 
<dt>Graph</dt> 
<dd>Jarkko Hietaniemi's classes for representing directed graphs.</dd> 
<dt>Parse::Yapp</dt> 
<dd>Another base class for <b>Graph::Reader::Dot</b>. The <b>Parse::Yapp</b> module comes with the following copyright notice: <p>The Parse::Yapp module and its related modules and shell scripts are copyright (c) 1998-1999 Francois Desarmenien, France. All rights reserved.</p> <p>You may use and distribute them under the terms of either the GNU General Public License or the Artistic License, as specified in the Perl README file.</p> <p>If you use the &quot;standalone parser&quot; option so people don't need to install Parse::Yapp on their systems in order to run you software, this copyright noticed should be included in your software copyright too, and the copyright notice in the embedded driver should be left untouched.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Mark A. Hillebrand &lt;mah@wjpserver.cs.uni-sb.de&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2001 by Mark A. Hillebrand. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
