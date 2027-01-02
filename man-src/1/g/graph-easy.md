---
title: "graph-easy(1)"
name: "graph-easy"
section: "1"
letter: "g"
url: "/docs/linux/man/1-graph-easy/"
description: "graph-easy – render/convert graphs in/from various formats"
---

<p>graph-easy – render/convert graphs in/from various formats</p> <h2>SYNOPSIS</h2>
<p>Convert between graph formats and layout/render graphs:</p><pre><code>        graph-easy [options] [inputfile [outputfile]]
        echo "[ Bonn ] - car -&gt; [ Berlin ]" | graph-easy
        graph-easy --input=graph.dot --as_ascii
        graph-easy --html --output=mygraph.html graph.txt
        graph-easy graph.txt graph.svg
        graph-easy graph.txt --as_dot | dot -Tpng -o graph.png
        graph-easy graph.txt --png
        graph-easy graph.vcg --dot
        graph-easy graph.dot --gdl
        graph-easy graph.dot --graphml</code></pre><h2>ARGUMENTS</h2>
<p>Here are the most important options, more are listed in the full documentation:</p>
<dl> 
<dt>--help</dt> 
<dd>Print the full documentation, not just this short overview.</dd> 
<dt>--input</dt> 
<dd>Specify the input file name. Example:  <pre>    graph-easy --input=input.txt
    </pre> <p>The format will be auto-detected, override it with --from.</p> </dd> 
<dt>--output</dt> 
<dd>Specify the output file name. Example:  <pre>    graph-easy --output=output.txt input.txt
    </pre> </dd> 
<dt>--as</dt> 
<dd>Specify the output format. Example:  <pre>    graph-easy --as=ascii input.txt
    </pre> <p>Valid formats are:</p>  <pre>    ascii       ASCII art rendering
    boxart      Unicode Boxart rendering
    html        HTML
    svg         Scalable Vector Graphics
    graphviz    the DOT language
    dot         alias for &quot;graphviz&quot;
    txt         Graph::Easy text
    vcg         VCG (Visualizing Compiler Graphs - a subset of GDL) text
    gdl         GDL (Graph Description Language) text
    graphml     GraphML
    </pre> <p>In addition, the following formats are understood and piped through the program specified with the --renderer option (default: dot):</p>  <pre>    bmp         Windows bitmap
    gif         GIF
    hpgl        HP-GL/2 vector graphic
    jpg         JPEG
    pcl         PCL printer language
    pdf         PDF
    png         PNG
    ps          Postscript
    ps2         Postscript with PDF notations (see graphviz documentation)
    tga         Targa bitmap
    tif         TIFF bitmap
    </pre> <p>The default format will be determined by the output filename extension, and is &quot;ascii&quot;, if the output filename was not set.</p> <p>You can also use <b>ONE</b> argument of the form &quot;--as_ascii&quot; or &quot;--ascii&quot;.</p> </dd> 
<dt>--from</dt> 
<dd>Specify the input format. Valid formats are:  <pre>    graphviz    the DOT language
    txt         Graph::Easy text
    vcg         VCG text
    gdl         GDL (Graph Description Language) text
    </pre> <p>If not specified, the input format is auto-detected.</p> <p>You can also use <b>ONE</b> argument of the form &quot;--from_dot&quot;, etc.</p> </dd> 
<dt>--renderer</dt> 
<dd>The external program (default: &quot;dot&quot;) used to render the output formats like &quot;png&quot;, &quot;jpg&quot; etc. Some choices are &quot;neato&quot;, &quot;twopi&quot;, &quot;fdp&quot; or &quot;circo&quot;.</dd> 
<dt>--parse</dt> 
<dd>Input will only be parsed, without any output generation. Useful in combination with &quot;--debug=1&quot; or &quot;--stats&quot;. Example:  <pre>    graph-easy input.txt --parse --debug=1
    </pre> </dd> 
<dt>--stats</dt> 
<dd>Write various statistics about the input graph to STDERR. Best used in combination with &quot;--parse&quot;:  <pre>    graph-easy input.txt --parse --stats
    </pre> </dd> 
<dt>--timeout</dt> 
<dd>Set the timeout <b>in seconds</b> for the Graph::Easy layouter that generates ASCII, HTML, SVG or boxart output. If the layout does not finish in this time, it will be aborted. Example:  <pre>    graph-easy input.txt --timeout=500
    </pre> <p>Conversion to DOT, VCG/GDL, GraphML or plain text ignores the timeout.</p> <p>The default is 240 seconds (4 minutes).</p> </dd> 
<dt>--verbose</dt> 
<dd>Write info regarding the conversion process to STDERR.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>&quot;graph-easy&quot; reads a description of a graph (a connected network of nodes and edges, not a pie chart :-) and then converts this to the desired output format.</p>
<p>By default, the input will be read from STDIN, and the output will go to STDOUT. The input is expected to be encoded in UTF-8, the output will also be UTF-8.</p>
<p>It understands the following formats as input:</p>

<pre>    Graph::Easy  http://bloodgate.com/perl/graph/manual/
    DOT          http://www.graphviz.org/
    VCG          http://rw4.cs.uni-sb.de/~sander/html/gsvcg1.html
    GDL          http://www.aisee.com/
</pre>
<p>The formats are automatically detected, regardless of the input file name, but you can also explicitly declare your input to be in one specific format.</p>
<p>The output can be a dump of the graph in one of the following formats:</p>

<pre>    Graph::Easy  http://bloodgate.com/perl/graph/manual/
    DOT          http://www.graphviz.org/
    VCG          http://rw4.cs.uni-sb.de/~sander/html/gsvcg1.html
    GDL          http://www.aisee.com/
    GraphML      http://graphml.graphdrawing.org/
</pre>
<p>In addition, &quot;Graph::Easy&quot; can also create layouts of graphs in one of the following output formats:</p>

<pre>    HTML   SVG   ASCII   BOXART
</pre>
<p>Note that for SVG output, you need to install the module Graph::Easy::As_svg first.</p>
<p>As a shortcut, you can also specify the output format as 'png', this will cause &quot;graph-easy&quot; to pipe the input in graphviz format to the &quot;dot&quot; program to create a PNG file in one step. The following two examples are equivalent:</p>

<pre>    graph-easy graph.txt --dot | dot -Tpng -o graph.png
    graph-easy graph.txt --png
</pre> <h2>OTHER ARGUMENTS</h2>
<p>&quot;graph-easy&quot; supports a few more arguments in addition to the ones from above:</p>
<dl> 
<dt>--version</dt> 
<dd>Write version info and exit.</dd> 
<dt>--debug=N</dt> 
<dd>Set the debug level (1..3). Warning, this will generate huge amounts of hard to understand output on STDERR. Example:  <pre>        graph-easy input.txt --output=test.html --debug=1
    </pre> </dd> 
<dt>--png, --dot, --vcg, --gdl, --txt, --ascii, --boxart, --html, --svg</dt> 
<dd>Given exactly one of these options, produces the desired output format.</dd>
</dl> <h2>EXAMPLES</h2> <h3>ASCII output</h3>
<pre>        echo &quot;[ Bonn ] -- car --&gt; [ Berlin ], [ Ulm ]&quot; | graph-easy
        +--------+  car   +-----+
        |  Bonn  | -----&gt; | Ulm |
        +--------+        +-----+
          |
          | car
          v
        +--------+
        | Berlin |
        +--------+
</pre> <h3>Graphviz example output</h3>
<pre>        echo &quot;[ Bonn ] -- car --&gt; [ Berlin ], [ Ulm ]&quot; | graph-easy --dot
        digraph GRAPH_0 {
          edge [ arrowhead=open ];
          graph [ rankdir=LR ];
          node [
            fontsize=11,
            fillcolor=white,
            style=filled,
            shape=box ];
          Bonn -&gt; Ulm [ label=car ]
          Bonn -&gt; Berlin [ label=car ]
        }
</pre> <h3>VCG example output</h3>
<pre>        echo &quot;[ Bonn ] -- car --&gt; [ Berlin ], [ Ulm ]&quot; | graph-easy --vcg
        graph: {
          title: &quot;Untitled graph&quot;
          node: { title: &quot;Berlin&quot; }
          node: { title: &quot;Bonn&quot; }
          node: { title: &quot;Ulm&quot; }
          edge:  { label: &quot;car&quot; sourcename: &quot;Bonn&quot; targetname: &quot;Ulm&quot; }
          edge:  { label: &quot;car&quot; sourcename: &quot;Bonn&quot; targetname: &quot;Berlin&quot; }
        }
</pre> <h3>GDL example output</h3>
<p>GDL (Graph Description Language) is a superset of VCG, and thus the output will look almost the same as VCG:</p>

<pre>        echo &quot;[ Bonn ] -- car --&gt; [ Berlin ], [ Ulm ]&quot; | graph-easy --gdl
        graph: {
          title: &quot;Untitled graph&quot;
          node: { title: &quot;Berlin&quot; }
          node: { title: &quot;Bonn&quot; }
          node: { title: &quot;Ulm&quot; }
          edge:  { label: &quot;car&quot; source: &quot;Bonn&quot; target: &quot;Ulm&quot; }
          edge:  { label: &quot;car&quot; source: &quot;Bonn&quot; target: &quot;Berlin&quot; }
        }
</pre> <h3>GraphML example output</h3>
<p>GraphML is XML:</p>

<pre>        echo &quot;[ Bonn ] -- car --&gt; [ Berlin ], [ Ulm ]&quot; | graph-easy --graphml
        &lt;?xml version=&quot;1.0&quot; encoding=&quot;UTF-8&quot;?&gt;
        &lt;graphml xmlns=&quot;http://graphml.graphdrawing.org/xmlns&quot;
            xmlns:xsi=&quot;http://www.w3.org/2001/XMLSchema-instance&quot;
            xsi:schemaLocation=&quot;http://graphml.graphdrawing.org/xmlns
             http://graphml.graphdrawing.org/xmlns/1.0/graphml.xsd&quot;&gt;
          &lt;!-- Created by Graph::Easy v0.58 at Mon Aug 20 00:01:25 2007 --&gt;
          &lt;key id=&quot;d0&quot; for=&quot;edge&quot; attr.name=&quot;label&quot; attr.type=&quot;string&quot;/&gt;
          &lt;graph id=&quot;G&quot; edgedefault=&quot;directed&quot;&gt;
            &lt;node id=&quot;Berlin&quot;&gt;
        &lt;/node&gt;
            &lt;node id=&quot;Bonn&quot;&gt;
        &lt;/node&gt;
            &lt;node id=&quot;Ulm&quot;&gt;
        &lt;/node&gt;
            &lt;edge source=&quot;Bonn&quot; target=&quot;Berlin&quot;&gt;
              &lt;data key=&quot;d0&quot;&gt;car&lt;/data&gt;
        &lt;/edge&gt;
            &lt;edge source=&quot;Bonn&quot; target=&quot;Ulm&quot;&gt;
              &lt;data key=&quot;d0&quot;&gt;car&lt;/data&gt;
        &lt;/edge&gt;
          &lt;/graph&gt;
        &lt;graphml&gt;
</pre> <h2>CAVEATS</h2>
<p>Please note that it is impossible to convert 100% from one format to another format since every graph language out there has features that are unique to only this language.</p>
<p>In addition, the conversion process always converts the input first into an Graph::Easy graph, and then to the desired output format.</p>
<p>This means that only features and attributes that are actually valid in Graph::Easy are supported yet. Work in making Graph::Easy an universal format supporting as much as possible is still in progress.</p>
<p>Attributes that are not yet supported natively by Graph::Easy are converted to custom attributes with a prefixed &quot;x-format-&quot;, f.i. &quot;x-dot-&quot;. Upon output to the same format, these are converted back, but conversion to a different format will lose these attributes.</p>
<p>For a list of what problems still remain, please see the TODO file in the &quot;Graph::Easy&quot; distribution on CPAN:</p>
<p>&lt;http://search.cpan.org/~tels/Graph-Easy/&gt;</p>
<p>If you notice anything wrong, or miss attributes, please file a bug report on</p>
<p>&lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=Graph-Easy&gt;</p>
<p>so we can fix it and include the missing things into Graph::Easy!</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GPL.</p>
<p>See the LICENSE file of Graph::Easy for a copy of the GPL.</p>
<p>This product includes color specifications and designs developed by Cynthia Brewer (&lt;http://colorbrewer.org/&gt;). See the LICENSE file for the full license text that applies to these color schemes.</p> <h2>AUTHOR</h2>
<p>Copyright (C) 2004 - 2008 by Tels &lt;http://bloodgate.com&gt;</p> <h2>SEE ALSO</h2>
<p>More information can be found in the online manual of Graph::Easy:</p>
<p>&lt;http://bloodgate.com/perl/graph/manual/&gt;</p>
<p>See also: Graph::Easy, Graph::Easy::Manual</p>
