---
title: "tcldot(3)"
name: "tcldot"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tcldot/"
description: "tcldot – graph manipulation in tcl"
---

<p>tcldot – graph manipulation in tcl</p>
 <h2>SYNOPSIS</h2>
<pre><code>#!/usr/local/bin/tclsh
package require Tcldot</code></pre><h2>USAGE</h2>
<p>Requires the dynamic loading facilities of tcl7.6 or later.</p>
 <h2>INTRODUCTION</h2>
<p><b>tcldot</b> is a tcl dynamically loaded extension that incorporates the directed graph facilities of <b><a href="/docs/linux/man/1-dot/">dot</a>(1),</b> and the undirected graph facilities of <b><a href="/docs/linux/man/1-neato/">neato</a>(1),</b> into tcl and provides a set of commands to control those facilities. <b>tcldot</b> converts <b>dot</b> and <b>neato</b> from batch processing tools to an interpreted and, if needed, interactive set of graph manipulation facilities.</p>
 <h2>COMMANDS</h2>
<p><b>tcldot</b> initially adds only three commands to tcl, namely <b>dotnew,</b> <b>dotread,</b> and <b>dotstring.</b> These commands return a handle for the graph that has just been created and that handle can then be used as a command for further actions on the graph.</p>
<p>All other &quot;commands&quot; are of the form:</p>
<dl> 
 
<dd><i>handle</i> <b>&lt;method&gt;</b> <i>parameters</i></dd>
</dl>
<p>Many of the methods return further handles of graphs, nodes of edges, which are themselves registered as commands.</p>
<p>The methods are described in detail below, but in summary:</p>
<p>Graph methods are:</p>
<dl> 
 
<dd><b>addedge, addnode, addsubgraph, countedges, countnodes, layout, listattributes, listedgeattributes, listnodeattributes, listedges, listnodes, listnodesrev, listsubgraphs, render, rendergd, queryattributes, queryedgeattributes, querynodeattributes, queryattributevalues, queryedgeattributevalues, querynodeattributevalues, setattributes, setedgeattributes, setnodeattributes, showname, write.</b></dd>
</dl>
<p>Node methods are:</p>
<dl> 
 
<dd><b>addedge, listattributes, listedges, listinedges, listoutedges, queryattributes, queryattributevalues, setattributes, showname.</b></dd>
</dl>
<p>Edge methods are:</p>
<dl> 
 
<dd><b>delete, listattributes, listnodes, queryattributes, queryattributevalues, setattributes, showname.</b>  </dd>
</dl>
<dl> 
<dt><b>dotnew</b> <i>graphType ?attributeName attributeValue? ?...?</i></dt> 
<dd> <p>creates a new empty graph and returns its <i>graphHandle.</i></p> <p><i>graphType</i> can be any supported by <b><a href="/docs/linux/man/1-dot/">dot</a>(1)</b> namely: &quot;graph,&quot; &quot;digraph,&quot; &quot;graphstrict,&quot; or &quot;digraphstrict.&quot; (In digraphs edges have a direction from tail to head. &quot;Strict&quot; graphs or digraphs collapse multiple edges between the same pair of nodes into a single edge.)</p> <p>Following the mandatory <i>graphType</i> parameter the <b>dotnew</b> command will accept an arbitrary number of attribute name/value pairs for the graph. Certain special graph attributes and permitted values are described in <b><a href="/docs/linux/man/1-dot/">dot</a>(1),</b> but the programmer can arbitrarily invent and assign values to additional attributes beyond these. In <b>dot</b> the attribute name is separated from the value by an &quot;=&quot; character. In <b>tcldot</b> the &quot;=&quot; has been replaced by a &quot; &quot; (space) to be more consistent with <b>tcl</b> syntax. e.g.</p> <pre>    set g [dotnew digraph rankdir LR]
    </pre> </dd> 
<dt><b>dotread</b> <i>fileHandle</i></dt> 
<dd> <p>reads in a dot-language description of a graph from a previously opened file identified by the <i>fileHandle.</i> The command returns the <i>graphHandle</i> of the newly read graph. e.g.</p> <pre>    set f [open test.dot r]
    set g [dotread $f]
    </pre> </dd> 
<dt><b>dotstring</b> <i>string</i></dt> 
<dd> <p>reads in a dot-language description of a graph from a Tcl string; The command returns the <i>graphHandle</i> of the newly read graph. e.g.</p> <pre>    set g [dotstring $dotsyntaxstring]
    </pre> </dd> 
<dt><i>graphHandle</i> <b>addnode</b> <i>?nodeName? ?attributeName attributeValue? ?...?</i></dt> 
<dd> <p>creates a new node in the graph whose handle is <i>graphHandle</i> and returns its <i>nodeHandle.</i> The handle of a node is a string like: &quot;node0&quot; where the integer value is different for each node. There can be an arbitrary number of attribute name/value pairs for the node. Certain special node attributes and permitted values are described in <b><a href="/docs/linux/man/1-dot/">dot</a>(1),</b> but the programmer can arbitrarily invent and assign values to additional attributes beyond these. e.g.</p> <pre>    set n [$g addnode &quot;N&quot; label &quot;Top\nNode&quot; shape triangle eggs easyover]
    </pre> A possible cause of confusion in <b>tcldot</b> is the distinction between handles, names, labels, and variables. The distinction is primarily in who owns them. Handles are owned by tcldot and are guaranteed to be unique within one interpreter session. Typically handles are assigned to variables, like &quot;n&quot; above, for manipulation within a tcl script. Variables are owned by the programmer. Names are owned by the application that is using the graph, typically names are important when reading in a graph from an external program or file. Labels are the text that is displayed with the node (or edge) when the graph is displayed, labels are meaningful to the reader of the graph. Only the handles and variables are essential to <b>tcldot's</b> ability to manipulate abstract graphs. If a name is not specified then it defaults to the string representation of the handle, if a label is not specified then it defaults to the name.  </dd> 
<dt><i>graphHandle</i> <b>addedge</b> <i>tailNode headNode ?attributeName attributeValue? ?...?</i></dt> 
<dd> <p>creates a new edge in the graph whose handle is <i>graphHandle</i> and returns its <b>edgeHandle.</b> <i>tailNode</i> and <i>headNode</i> can be specified either by their <i>nodeHandle</i> or by their <i>nodeName.</i> e.g.</p> <pre>    set n [$g addnode]
    set m [$g addnode]
    $g addedge $n $m label &quot;NM&quot;
    $g addnode N
    $g addnode M
    $g addedge N M label &quot;NM&quot;
    </pre> The argument is recognized as a handle if possible and so it is best to avoid names like &quot;node6&quot; for nodes. If there is potential for conflict then use <b>findnode</b> to translate explicitly from names to handles. e.g. <pre>    $g addnode &quot;node6&quot;
    $g addnode &quot;node99&quot;
    $g addedge [$g findnode &quot;node6&quot;] [$g findnode &quot;node99&quot;]
    </pre> There can be an arbitrary number of attribute name/value pairs for the edge. Certain special edge attributes and permitted values are described in <b><a href="/docs/linux/man/1-dot/">dot</a>(1),</b> but the programmer can arbitrarily invent and assign values to additional attributes beyond these.  </dd> 
<dt><i>graphHandle</i> <b>addsubgraph</b> <i>?graphName? ?attributeName attributeValue? ?...?</i></dt> 
<dd> <p>creates a new subgraph in the graph and returns its <i>graphHandle.</i> If the <i>graphName</i> is omitted then the name of the subgraph defaults to it's <i>graphHandle.</i> There can be an arbitrary number of attribute name/value pairs for the subgraph. Certain special graph attributes and permitted values are described in <b><a href="/docs/linux/man/1-dot/">dot</a>(1),</b> but the programmer can arbitrarily invent and assign values to additional attributes beyond these. e.g.</p> <pre>    set sg [$g addsubgraph dinglefactor 6]
    </pre> Clusters, as described in <b><a href="/docs/linux/man/1-dot/">dot</a>(1),</b> are created by giving the subgraph a name that begins with the string: &quot;cluster&quot;. Cluster can be labelled by using the <i>label</i> attribute. e.g. <pre>    set cg [$g addsubgraph cluster_A label dongle dinglefactor 6]
    </pre> </dd> 
<dt><i>nodeHandle</i> <b>addedge</b> <i>headNode ?attributeName attributeValue? ?...?</i></dt> 
<dd> <p>creates a new edge from the tail node identified by tha <i>nodeHandle</i> to the <i>headNode</i> which can be specified either by <i>nodeHandle</i> or by <i>nodeName</i> (with preference to recognizing the argument as a handle). The graph in which this is drawn is the graph in which both nodes are members. There can be an arbitrary number of attribute name/value pairs for the edge. These edge attributes and permitted values are described in <b><a href="/docs/linux/man/1-dot/">dot</a>(1).</b> e.g.</p> <pre>    [$g addnode] addedge [$g addnode] label &quot;NM&quot;
    </pre> </dd> 
<dt><i>graphHandle</i> <b>delete</b></dt> 
 
<dt><i>nodeHandle</i> <b>delete</b></dt> 
 
<dt><i>edgeHandle</i> <b>delete</b></dt> 
<dd> <p>Delete all data structures associated with the graph, node or edge from the internal storage of the interpreter. Deletion of a node also results in the the deletion of all subtending edges on that node. Deletion of a graph also results in the deletion of all nodes and subgraphs within that graph (and hence all edges too). The return from these delete commands is a null string.</p>  </dd> 
<dt><i>graphHandle</i> <b>countnodes</b></dt> 
 
<dt><i>graphHandle</i> <b>countedges</b></dt> 
<dd> <p>Returns the number of nodes, or edges, in the graph.</p>  </dd> 
<dt><i>graphHandle</i> <b>listedges</b></dt> 
 
<dt><i>graphHandle</i> <b>listnodes</b></dt> 
 
<dt><i>graphHandle</i> <b>listnodesrev</b></dt> 
 
<dt><i>graphHandle</i> <b>listsubgraphs</b></dt> 
 
<dt><i>nodeHandle</i> <b>listedges</b></dt> 
 
<dt><i>nodeHandle</i> <b>listinedges</b></dt> 
 
<dt><i>nodeHandle</i> <b>listoutedges</b></dt> 
 
<dt><i>edgeHandle</i> <b>listnodes</b></dt> 
<dd> <p>Each return a list of handles of graphs, nodes or edges, as appropriate.</p>  </dd> 
<dt><i>graphHandle</i> <b>findnode</b> <i>nodeName</i></dt> 
 
<dt><i>graphHandle</i> <b>findedge</b> <i>tailnodeName headNodeName</i></dt> 
 
<dt><i>nodeHandle</i> <b>findedge</b> <i>nodeName</i></dt> 
<dd> <p>Each return the handle of the item if found, or an error if none are found. For non-strict graphs when there are multiple edges between two nodes <b>findedge</b> will return an arbitrary edge from the set.</p>  </dd> 
<dt><i>graphHandle</i> <b>showname</b></dt> 
 
<dt><i>nodeHandle</i> <b>showname</b></dt> 
 
<dt><i>edgeHandle</i> <b>showname</b></dt> 
<dd> <p>Each return the name of the item. Edge names are of the form: &quot;a-&gt;b&quot; where &quot;a&quot; and &quot;b&quot; are the names of the nodes and the connector &quot;-&gt;&quot; indicates the tail-to-head direction of the edge. In undirected graphs the connector &quot;--&quot; is used.</p>  </dd> 
<dt><i>graphHandle</i> <b>setnodeattributes</b> <i>attributeName attributeValue ?...?</i></dt> 
 
<dt><i>graphHandle</i> <b>setedgeattributes</b> <i>attributeName attributeValue ?...?</i></dt> 
<dd> <p>Set one or more default attribute name/values that are to apply to all nodes (edges) unless overridden by subgraphs or per-node (per-edge) attributes.</p>  </dd> 
<dt><i>graphHandle</i> <b>listnodeattributes</b></dt> 
 
<dt><i>graphHandle</i> <b>listedgeattributes</b></dt> 
<dd> <p>Return a list of attribute names.</p>  </dd> 
<dt><i>graphHandle</i> <b>querynodeattributes</b> <i>attributeName ?...?</i></dt> 
 
<dt><i>graphHandle</i> <b>queryedgeattributes</b> <i>attributeName ?...?</i></dt> 
<dd> <p>Return a list of default attribute value, one value for each of the attribute names provided with the command.</p>  </dd> 
<dt><i>graphHandle</i> <b>querynodeattributes</b> <i>attributeName ?...?</i></dt> 
 
<dt><i>graphHandle</i> <b>queryedgeattributes</b> <i>attributeName ?...?</i></dt> 
<dd> <p>Return a list of pairs of attrinute name and default attribute value, one pair for each of the attribute names provided with the command.</p>  </dd> 
<dt><i>graphHandle</i> <b>setattributes</b> <i>attributeName attributeValue ?...?</i></dt> 
 
<dt><i>nodeHandle</i> <b>setattributes</b> <i>attributeName attributeValue ?...?</i></dt> 
 
<dt><i>edgeHandle</i> <b>setattributes</b> <i>attributeName attributeValue ?...?</i></dt> 
<dd> <p>Set one or more attribute name/value pairs for a specific graph, node, or edge instance.</p>  </dd> 
<dt><i>graphHandle</i> <b>listattributes</b></dt> 
 
<dt><i>nodeHandle</i> <b>listattributes</b></dt> 
 
<dt><i>edgeHandle</i> <b>listattributes</b></dt> 
<dd> <p>Return a list of attribute names (attribute values are provided by <b>queryattribute</b></p>  </dd> 
<dt><i>graphHandle</i> <b>queryattributes</b> <i>attributeName ?...?</i></dt> 
 
<dt><i>nodeHandle</i> <b>queryattributes</b> <i>attributeName ?...?</i></dt> 
 
<dt><i>edgeHandle</i> <b>queryattributes</b> <i>attributeName ?...?</i></dt> 
<dd> <p>Return a list of attribute value, one value for each of the attribute names provided with the command.</p>  </dd> 
<dt><i>graphHandle</i> <b>queryattributevalues</b> <i>attributeName ?...?</i></dt> 
 
<dt><i>nodeHandle</i> <b>queryattributevalues</b> <i>attributeName ?...?</i></dt> 
 
<dt><i>edgeHandle</i> <b>queryattributevalues</b> <i>attributeName ?...?</i></dt> 
<dd> <p>Return a list of pairs or attribute name and attribute value, one value for each of the attribute names provided with the command.</p>  </dd> 
<dt><i>graphHandle</i> <b>layout ?dot|neato|circo|twopi|fdp|nop?</b></dt> 
<dd> <p>Annotate the graph with layout information. This commands takes an abstract graph add shape and position information to it according to the layout engine's rules of eye-pleasing graph layout. If the layout engine is unspecified then it defaults to <b>dot</b> for directed graphs, and <b>neato</b> otherwise. If the <b>nop</b> engine is specified then layout information from the input graph is used. The result of the layout is stored as additional attributes name/value pairs in the graph, node and edges. These attributes are intended to be interpreted by subsequent <i>write</i> or <i>render</i> commands.</p>  </dd> 
<dt><i>graphHandle</i> <b>write</b> <i>fileHandle format ?dot|neato|circo|twopi|fdp|nop?</i></dt> 
<dd> <p>Write a graph to the open file represented by <i>fileHandle</i> in a specific <i>format.</i> Possible <i>formats</i> are: &quot;ps&quot; &quot;mif&quot; &quot;plain&quot; &quot;dot&quot; &quot;gif&quot; &quot;ismap&quot; If the layout hasn't been already done, then it will be done as part of this operation using the same rules for selecting the layout engine as for the layout command.</p>  </dd> 
<dt><i>graphHandle</i> <b>rendergd</b> <i>gdHandle</i></dt> 
<dd> <p>Generates a rendering of a graph to a new or existing gifImage structure (see <b>gdTcl(1)</b> ). Returns the <i>gdHandle</i> of the image. If the layout hasn't been already done, then it will be done as part of this operation using the same rules for selecting the layout engine as for the layout command.</p>  </dd> 
<dt><i>graphHandle</i> <b>render</b> <i>?canvas ?dot|neato|circo|twopi|fdp|nop??</i></dt> 
<dd> <p>If no <i>canvas</i> argument is provided then <b>render</b> returns a string of commands which, when evaluated, will render the graph to a <b>Tk</b> canvas whose <i>canvasHandle</i> is available in variable <b>$c</b></p> <p>If a <i>canvas</i> argument is provided then <b>render</b> produces a set of commands for <i>canvas</i> instead of $c.</p> <p>If the layout hasn't been already done, then it will be done as part of this operation using the same rules for selecting the layout engine as for the layout command.</p> <pre>    #!/usr/local/bin/wish
    package require Tcldot
    set c [canvas .c]
    pack $c
    set g [dotnew digraph rankdir LR]
    $g setnodeattribute style filled color white
    [$g addnode Hello] addedge [$g addnode World!]
    $g layout
    if {[info exists debug]} {
        puts [$g render]         ;# see what render produces
    }
    eval [$g render]
    </pre> <p><b>Render</b> generates a series of canvas commands for each graph element, for example a node typically consist of two items on the canvas, one for the shape and the other for the label. The canvas items are automatically <i>tagged</i> (See <b>canvas(n)</b> ) by the commands generated by render. The tags take one of two forms: text items are tagged with 0&lt;handle&gt; and shapes and lines are rendered with 1&lt;handle&gt;.</p> <p>The tagging can be used to recognize when a user wants to interact with a graph element using the mouse. See the script in <i>examples/disp</i> of the tcldot distribution for a demonstration of this facility.</p>  </dd>
</dl> <h2>BUGS</h2>
<p>Still batch-oriented. It would be nice if the layout was maintained incrementally. (The intent is to address this limitation in graphviz_2_0.)</p>
 <h2>AUTHOR</h2>
<p>John Ellson (ellson@graphviz.org)</p>
 <h2>ACKNOWLEDGEMENTS</h2>
<p>John Ousterhout, of course, for <b>tcl</b> and <b>tk.</b> Steven North and Eleftherios Koutsofios for <b>dot.</b> Karl Lehenbauer and Mark Diekhans of NeoSoft for the handles.c code which was derived from tclXhandles.c. Tom Boutell of the Quest Center at Cold Spring Harbor Labs for the gif drawing routines. Spencer Thomas of the University of Michigan for gdTcl.c. Dayatra Shands for coding much of the initial implementation of <b>tcldot.</b></p>
 <h2>KEYWORDS</h2>
<p>graph, tcl, tk, dot, neato.</p>
