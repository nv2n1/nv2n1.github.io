---
title: "GraphViz(3)"
name: "graphviz"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graphviz/"
description: "GraphViz – Interface to AT&T's GraphViz. Deprecated. See GraphViz2"
---

<p>GraphViz – Interface to AT&amp;T's GraphViz. Deprecated. See GraphViz2</p> <h2>SYNOPSIS</h2>
<pre><code>  use GraphViz;
  my $g = GraphViz-&gt;new();
  $g-&gt;add_node('London');
  $g-&gt;add_node('Paris', label =&gt; 'City of\nlurve');
  $g-&gt;add_node('New York');
  $g-&gt;add_edge('London' =&gt; 'Paris');
  $g-&gt;add_edge('London' =&gt; 'New York', label =&gt; 'Far');
  $g-&gt;add_edge('Paris' =&gt; 'London');
  print $g-&gt;as_png;</code></pre><h2>DESCRIPTION</h2>
<p>This module provides an interface to layout and image generation of directed and undirected graphs in a variety of formats (PostScript, PNG, etc.) using the &quot;dot&quot;, &quot;neato&quot;, &quot;twopi&quot;, &quot;circo&quot; and &quot;fdp&quot; programs from the Graphviz project (http://www.graphviz.org/ or http://www.research.att.com/sw/tools/graphviz/).</p>
<p>GraphViz is deprecated in favour of GraphViz2.</p> <h2>Installation</h2>
<p>Of course you need to install AT&amp;T's Graphviz before using this module. See &lt;http://www.graphviz.org/Download.php&gt;.</p>
<p>You are strongly advised to download the stable version of Graphviz, because the development snapshots (click on 'Source code'), are sometimes non-functional.</p>
<p>Install GraphViz as you would for any &quot;Perl&quot; module:</p>
<p>Run:</p>

<pre>        cpanm GraphViz
        Note: cpanm ships in App::cpanminus. See also App::perlbrew.
</pre>
<p>or run:</p>

<pre>        sudo cpan GraphViz
</pre>
<p>or unpack the distro, and then either:</p>

<pre>        perl Build.PL
        ./Build
        ./Build test
        sudo ./Build install
</pre>
<p>or:</p>

<pre>        perl Makefile.PL
        make (or dmake or nmake)
        make test
        make install
</pre> <h2>Overview</h2> <h3>Modules in this distro</h3>
<dl> 
<dt>o GraphViz</dt> 
 
<dt>o GraphViz::No</dt> 
 
<dt>o GraphViz::Small</dt> 
 
<dt>o GraphViz::Regex</dt> 
 
<dt>o GraphViz::XML</dt> 
 
<dt>o GraphViz::Data::Grapher</dt> 
 
<dt>o GraphViz::Parse::RecDescent</dt> 
 
<dt>o GraphViz::Parse::Yacc</dt> 
 
<dt>o GraphViz::Parse::Yapp</dt> 

</dl> <h3>What is a graph?</h3>
<p>A (undirected) graph is a collection of nodes linked together with edges.</p>
<p>A directed graph is the same as a graph, but the edges have a direction.</p> <h3>What is GraphViz?</h3>
<p>This module is an interface to the GraphViz toolset (http://www.graphviz.org/). The GraphViz tools provide automatic graph layout and drawing. This module simplifies the creation of graphs and hides some of the complexity of the GraphViz module.</p>
<p>Laying out graphs in an aesthetically-pleasing way is a hard problem - there may be multiple ways to lay out the same graph, each with their own quirks. GraphViz luckily takes part of this hard problem and does a pretty good job in a couple of seconds for most graphs.</p> <h3>Why should I use this module?</h3>
<p>Observation aids comprehension. That is a fancy way of expressing that popular faux-Chinese proverb: &quot;a picture is worth a thousand words&quot;.</p>
<p>Text is not always the best way to represent anything and everything to do with a computer programs. Pictures and images are easier to assimilate than text. The ability to show a particular thing graphically can aid a great deal in comprehending what that thing really represents.</p>
<p>Diagrams are computationally efficient, because information can be indexed by location; they group related information in the same area. They also allow relations to be expressed between elements without labeling the elements.</p>
<p>A friend of mine used this to his advantage when trying to remember important dates in computer history. Instead of sitting down and trying to remember everything, he printed over a hundred posters (each with a date and event) and plastered these throughout his house. His spatial memory is still so good that asked last week (more than a year since the experiment) when Lisp was invented, he replied that it was upstairs, around the corner from the toilet, so must have been around 1958.</p>
<p>Spreadsheets are also a wonderfully simple graphical representation of computational models.</p> <h3>Applications</h3>
<p>Bundled with this module are several modules to help graph data structures (GraphViz::Data::Dumper), XML (GraphViz::XML), and Parse::RecDescent, Parse::Yapp, and yacc grammars (GraphViz::Parse::RecDescent, GraphViz::Parse::Yapp, and GraphViz::Parse::Yacc).</p>
<p>Note that Marcel Grunauer has released some modules on CPAN to graph various other structures. See GraphViz::DBI and GraphViz::ISA for example.</p>
<p>brian d foy has written an article about Devel::GraphVizProf for Dr. Dobb's Journal: http://www.ddj.com/columns/perl/2001/0104pl002/0104pl002.htm</p> <h3>Award winning!</h3>
<p>I presented a paper and talk on &quot;Graphing Perl&quot; using GraphViz at the 3rd German Perl Workshop and received the &quot;Best Knowledge Transfer&quot; prize.</p>

<pre>    Talk: http://www.astray.com/graphing_perl/graphing_perl.pdf
  Slides: http://www.astray.com/graphing_perl/
</pre> <h2>METHODS</h2> <h3>new</h3>
<p>This is the constructor. It accepts several attributes.</p>

<pre>  my $g = GraphViz-&gt;new();
  my $g = GraphViz-&gt;new(directed =&gt; 0);
  my $g = GraphViz-&gt;new(layout =&gt; 'neato', ratio =&gt; 'compress');
  my $g = GraphViz-&gt;new(rankdir  =&gt; 'BT');
  my $g = GraphViz-&gt;new(width =&gt; 8.5, height =&gt; 11);
  my $g = GraphViz-&gt;new(width =&gt; 30, height =&gt; 20,
                        pagewidth =&gt; 8.5, pageheight =&gt; 11);
</pre>
<p>The most two important attributes are 'layout' and 'directed'.</p>
<dl> 
<dt>layout</dt> 
<dd>The 'layout' attribute determines which layout algorithm GraphViz.pm will use. Possible values are:</dd>
</dl> <dl> 
<dt>dot</dt> 
<dd>The default GraphViz layout for directed graph layouts</dd> 
<dt>neato</dt> 
<dd>For undirected graph layouts - spring model</dd> 
<dt>twopi</dt> 
<dd>For undirected graph layouts - radial</dd> 
<dt>circo</dt> 
<dd>For undirected graph layouts - circular</dd> 
<dt>fdp</dt> 
<dd>For undirected graph layouts - force directed spring model</dd>
</dl> 
<dl> 
<dt>directed</dt> 
<dd>The 'directed' attribute, which defaults to 1 (true) specifies directed (edges have arrows) graphs. Setting this to zero produces undirected graphs (edges do not have arrows).</dd> 
<dt>rankdir</dt> 
<dd>Another attribute 'rankdir' controls the direction in which the nodes are linked together. The default is 'TB' (arrows from top to bottom). Other legal values are 'BT' (bottom-&gt;top), 'LR' (left-&gt;right) and 'RL' (right-&gt;left).</dd> 
<dt>width, height</dt> 
<dd>The 'width' and 'height' attributes control the size of the bounding box of the drawing in inches. This is more useful for PostScript output as for raster graphic (such as PNG) the pixel dimensions can not be set, although there are generally 96 pixels per inch.</dd> 
<dt>pagewidth, pageheight</dt> 
<dd>The 'pagewidth' and 'pageheight' attributes set the PostScript pagination size in inches. That is, if the image is larger than the page then the resulting PostScript image is a sequence of pages that can be tiled or assembled into a mosaic of the full image. (This only works for PostScript output).</dd> 
<dt>concentrate</dt> 
<dd>The 'concentrate' attribute controls enables an edge merging technique to reduce clutter in dense layouts of directed graphs. The default is not to merge edges.</dd> 
<dt>orientation</dt> 
<dd>This option controls the angle, in degrees, used to rotate polygon node shapes.</dd> 
<dt>random_start</dt> 
<dd>For undirected graphs, the 'random_start' attribute requests an initial random placement for the graph, which may give a better result. The default is not random.</dd> 
<dt>epsilon</dt> 
<dd>For undirected graphs, the 'epsilon' attribute decides how long the graph solver tries before finding a graph layout. Lower numbers allow the solver to fun longer and potentially give a better layout. Larger values can decrease the running time but with a reduction in layout quality. The default is 0.1.</dd> 
<dt>overlap</dt> 
<dd>The 'overlap' option allows you to set layout behavior for graph nodes that overlap. (From GraphViz documentation:) <p>Determines if and how node overlaps should be removed.</p> </dd>
</dl> <dl> 
<dt>true</dt> 
<dd>(the default) overlaps are retained.</dd> 
<dt>scale</dt> 
<dd>overlaps are removed by uniformly scaling in x and y.</dd> 
<dt>false</dt> 
<dd>If the value converts to &quot;false&quot;, node overlaps are removed by a Voronoi-based technique.</dd> 
<dt>scalexy</dt> 
<dd>x and y are separately scaled to remove overlaps.</dd> 
<dt>orthoxy, orthxy</dt> 
<dd>If the value is &quot;orthoxy&quot; or &quot;orthoyx&quot;, overlaps are moved by optimizing two constraint problems, one for the x axis and one for the y. The suffix indicates which axis is processed first. <p><b>NOTE</b>: The methods related to &quot;orthoxy&quot; and &quot;orthoyx&quot; are still evolving. The semantics of these may change, or these methods may disappear altogether.</p> </dd> 
<dt>compress</dt> 
<dd>If the value is &quot;compress&quot;, the layout will be scaled down as much as possible without introducing any overlaps.</dd>
</dl> <p>Except for the Voronoi method, all of these transforms preserve the orthogonal ordering of the original layout. That is, if the x coordinates of two nodes are originally the same, they will remain the same, and if the x coordinate of one node is originally less than the x coordinate of another, this relation will still hold in the transformed layout. The similar properties hold for the y coordinates.</p> <dl> 
<dt>no_overlap</dt> 
<dd>The 'no_overlap' overlap option, if set, tells the graph solver to not overlap the nodes. Deprecated, Use 'overlap' =&gt; 'false'.</dd> 
<dt>ratio</dt> 
<dd>The 'ratio' option sets the aspect ratio (drawing height/drawing width) for the drawing. Note that this is adjusted before the size attribute constraints are enforced. Default value is &quot;fill&quot;.</dd>
</dl> <dl> 
<dt>numeric</dt> 
<dd>If ratio is numeric, it is taken as the desired aspect ratio. Then, if the actual aspect ratio is less than the desired ratio, the drawing height is scaled up to achieve the desired ratio; if the actual ratio is greater than that desired ratio, the drawing width is scaled up.</dd> 
<dt>fill</dt> 
<dd>If ratio = &quot;fill&quot; and the size attribute is set, node positions are scaled, separately in both x and y, so that the final drawing exactly fills the specified size.</dd> 
<dt>compress</dt> 
<dd>If ratio = &quot;compress&quot; and the size attribute is set, dot attempts to compress the initial layout to fit in the given size. This achieves a tighter packing of nodes but reduces the balance and symmetry. This feature only works in dot.</dd> 
<dt>expand</dt> 
<dd>If ratio = &quot;expand&quot; the size attribute is set, and both the width and the height of the graph are less than the value in size, node positions are scaled uniformly until at least one dimension fits size exactly. Note that this is distinct from using size as the desired size, as here the drawing is expanded before edges are generated and all node and text sizes remain unchanged.</dd> 
<dt>auto</dt> 
<dd>If ratio = &quot;auto&quot; the page attribute is set and the graph cannot be drawn on a single page, then size is set to an ``ideal'' value. In particular, the size in a given dimension will be the smallest integral multiple of the page size in that dimension which is at least half the current size. The two dimensions are then scaled independently to the new size. This feature only works in dot.</dd>
</dl> 
<dl> 
<dt>bgcolor</dt> 
<dd>The 'bgcolor' option sets the background colour. A colour value may be &quot;h,s,v&quot; (hue, saturation, brightness) floating point numbers between 0 and 1, or an X11 color name such as 'white', 'black', 'red', 'green', 'blue', 'yellow', 'magenta', 'cyan', or 'burlywood'.</dd> 
<dt>name</dt> 
<dd>The 'name' option sets name of the graph. This option is useful in few situations, like client side image map generation, see cmapx. By default 'test' is used.</dd> 
<dt>node,edge,graph</dt> 
<dd>The 'node', 'edge' and 'graph' attributes allow you to specify global node, edge and graph attributes (in addition to those controlled by the special attributes described above). The value should be a hash reference containing the corresponding key-value pairs. For example, to make all nodes box-shaped (unless explicitly given another shape):  <pre>  my $g = GraphViz-&gt;new(node =&gt; {shape =&gt; 'box'});
    </pre> </dd>
</dl> <h3>add_node</h3>
<p>A graph consists of at least one node. All nodes have a name attached which uniquely represents that node.</p>
<p>The add_node method creates a new node and optionally assigns it attributes.</p>
<p>The simplest form is used when no attributes are required, in which the string represents the name of the node:</p>

<pre>  $g-&gt;add_node('Paris');
</pre>
<p>Various attributes are possible: &quot;label&quot; provides a label for the node (the label defaults to the name if none is specified). The label can contain embedded newlines with '\n', as well as '\c', '\l', '\r' for center, left, and right justified lines:</p>

<pre>  $g-&gt;add_node('Paris', label =&gt; 'City of\nlurve');
</pre>
<p>Attributes need not all be specified in the one line: successive declarations of the same node have a cumulative effect, in that any later attributes are just added to the existing ones. For example, the following two lines are equivalent to the one above:</p>

<pre>  $g-&gt;add_node('Paris');
  $g-&gt;add_node('Paris', label =&gt; 'City of\nlurve');
</pre>
<p>Note that multiple attributes can be specified. Other attributes include:</p>
<dl> 
<dt>height, width</dt> 
<dd>sets the minimum height or width</dd> 
<dt>shape</dt> 
<dd>sets the node shape. This can be one of: 'record', 'plaintext', 'ellipse', 'circle', 'egg', 'triangle', 'box', 'diamond', 'trapezium', 'parallelogram', 'house', 'hexagon', 'octagon'</dd> 
<dt>fontsize</dt> 
<dd>sets the label size in points</dd> 
<dt>fontname</dt> 
<dd>sets the label font family name</dd> 
<dt>color</dt> 
<dd>sets the outline colour, and the default fill colour if the 'style' is 'filled' and 'fillcolor' is not specified <p>A colour value may be &quot;h,s,v&quot; (hue, saturation, brightness) floating point numbers between 0 and 1, or an X11 color name such as 'white', 'black', 'red', 'green', 'blue', 'yellow', 'magenta', 'cyan', or 'burlywood'</p> </dd> 
<dt>fillcolor</dt> 
<dd>sets the fill colour when the style is 'filled'. If not specified, the 'fillcolor' when the 'style' is 'filled' defaults to be the same as the outline color</dd> 
<dt>style</dt> 
<dd>sets the style of the node. Can be one of: 'filled', 'solid', 'dashed', 'dotted', 'bold', 'invis'</dd> 
<dt>URL</dt> 
<dd>sets the url for the node in image map and PostScript files. The string '\N' value will be replaced by the node name. In PostScript files, URL information is embedded in such a way that Acrobat Distiller creates PDF files with active hyperlinks</dd>
</dl>
<p>If you wish to add an anonymous node, that is a node for which you do not wish to generate a name, you may use the following form, where the GraphViz module generates a name and returns it for you. You may then use this name later on to refer to this node:</p>

<pre>  my $nodename = $g-&gt;add_node('label' =&gt; 'Roman city');
</pre>
<p>Nodes can be clustered together with the &quot;cluster&quot; attribute, which is drawn by having a labelled rectangle around all the nodes in a cluster. An empty string means not clustered.</p>

<pre>  $g-&gt;add_node('London', cluster =&gt; 'Europe');
  $g-&gt;add_node('Amsterdam', cluster =&gt; 'Europe');
</pre>
<p>Clusters can also take a hashref so that you can set attributes:</p>

<pre>  my $eurocluster = {
    name      =&gt;'Europe',
    style     =&gt;'filled',
    fillcolor =&gt;'lightgray',
    fontname  =&gt;'arial',
    fontsize  =&gt;'12',
  };
  $g-&gt;add_node('London', cluster =&gt; $eurocluster, @default_attrs);
</pre>
<p>Nodes can be located in the same rank (that is, at the same level in the graph) with the &quot;rank&quot; attribute. Nodes with the same rank value are ranked together.</p>

<pre>  $g-&gt;add_node('Paris', rank =&gt; 'top');
  $g-&gt;add_node('Boston', rank =&gt; 'top');
</pre>
<p>Also, nodes can consist of multiple parts (known as ports). This is implemented by passing an array reference as the label, and the parts are displayed as a label. GraphViz has a much more complete port system, this is just a simple interface to it. See the 'from_port' and 'to_port' attributes of add_edge:</p>

<pre>  $g-&gt;add_node('London', label =&gt; ['Heathrow', 'Gatwick']);
</pre> <h3>add_edge</h3>
<p>Edges are directed (or undirected) links between nodes. This method creates a new edge between two nodes and optionally assigns it attributes.</p>
<p>The simplest form is when now attributes are required, in which case the nodes from and to which the edge should be are specified. This works well visually in the program code:</p>

<pre>  $g-&gt;add_edge('London' =&gt; 'Paris');
</pre>
<p>Attributes such as 'label' can also be used. This specifies a label for the edge. The label can contain embedded newlines with '\n', as well as '\c', '\l', '\r' for center, left, and right justified lines.</p>

<pre>  $g-&gt;add_edge('London' =&gt; 'New York', label =&gt; 'Far');
</pre>
<p>Note that multiple attributes can be specified. Other attributes include:</p>
<dl> 
<dt>minlen</dt> 
<dd>sets an integer factor that applies to the edge length (ranks for normal edges, or minimum node separation for flat edges)</dd> 
<dt>weight</dt> 
<dd>sets the integer cost of the edge. Values greater than 1 tend to shorten the edge. Weight 0 flat edges are ignored for ordering nodes</dd> 
<dt>fontsize</dt> 
<dd>sets the label type size in points</dd> 
<dt>fontname</dt> 
<dd>sets the label font family name</dd> 
<dt>fontcolor</dt> 
<dd>sets the label text colour</dd> 
<dt>color</dt> 
<dd>sets the line colour for the edge <p>A colour value may be &quot;h,s,v&quot; (hue, saturation, brightness) floating point numbers between 0 and 1, or an X11 color name such as 'white', 'black', 'red', 'green', 'blue', 'yellow', 'magenta', 'cyan', or 'burlywood'</p> </dd> 
<dt>style</dt> 
<dd>sets the style of the node. Can be one of: 'filled', 'solid', 'dashed', 'dotted', 'bold', 'invis'</dd> 
<dt>dir</dt> 
<dd>sets the arrow direction. Can be one of: 'forward', 'back', 'both', 'none'</dd> 
<dt>tailclip, headclip</dt> 
<dd>when set to false disables endpoint shape clipping</dd> 
<dt>arrowhead, arrowtail</dt> 
<dd>sets the type for the arrow head or tail. Can be one of: 'none', 'normal', 'inv', 'dot', 'odot', 'invdot', 'invodot.'</dd> 
<dt>arrowsize</dt> 
<dd>sets the arrow size: (norm_length=10,norm_width=5, inv_length=6,inv_width=7,dot_radius=2)</dd> 
<dt>headlabel, taillabel</dt> 
<dd>sets the text for port labels. Note that labelfontcolor, labelfontname, labelfontsize are also allowed</dd> 
<dt>labeldistance, port_label_distance</dt> 
<dd>sets the distance from the edge / port to the label. Also labelangle</dd> 
<dt>decorate</dt> 
<dd>if set, draws a line from the edge to the label</dd> 
<dt>samehead, sametail</dt> 
<dd>if set aim edges having the same value to the same port, using the average landing point</dd> 
<dt>constraint</dt> 
<dd>if set to false causes an edge to be ignored for rank assignment</dd>
</dl>
<p>Additionally, adding edges between ports of a node is done via the 'from_port' and 'to_port' parameters, which currently takes in the offset of the port (ie 0, 1, 2...).</p>

<pre>  $g-&gt;add_edge('London' =&gt; 'Paris', from_port =&gt; 0);
</pre> <h3>as_canon, as_text, as_gif etc. methods</h3>
<p>There are a number of methods which generate input for dot / neato / twopi / circo / fdp or output the graph in a variety of formats.</p>
<p>Note that if you pass a filename, the data is written to that filename. If you pass a filehandle, the data will be streamed to the filehandle. If you pass a scalar reference, then the data will be stored in that scalar. If you pass it a code reference, then it is called with the data (note that the coderef may be called multiple times if the image is large). Otherwise, the data is returned:</p>
<p><b>Win32 Note:</b> you will probably want to binmode any filehandles you write the output to if you want your application to be portable to Win32.</p>

<pre>  my $png_image = $g-&gt;as_png;
  # or
  $g-&gt;as_png(&quot;pretty.png&quot;); # save image
  # or
  $g-&gt;as_png(\*STDOUT); # stream image to a filehandle
  # or
  #g-&gt;as_png(\$text); # save data in a scalar
  # or
  $g-&gt;as_png(sub { $png_image .= shift });
</pre>
<dl> 
<dt>as_debug</dt> 
<dd>The as_debug method returns the dot file which we pass to GraphViz. It does not lay out the graph. This is mostly useful for debugging.  <pre>  print $g-&gt;as_debug;
    </pre> </dd> 
<dt>as_canon</dt> 
<dd>The as_canon method returns the canonical dot / neato / twopi / circo / fdp file which corresponds to the graph. It does not layout the graph - every other as_* method does.  <pre>  print $g-&gt;as_canon;
  # prints out something like:
  digraph test {
      node [    label = &quot;\N&quot; ];
      London [label=London];
      Paris [label=&quot;City of\nlurve&quot;];
      New_York [label=&quot;New York&quot;];
      London -&gt; Paris;
      London -&gt; New_York [label=Far];
      Paris -&gt; London;
  }
    </pre> </dd> 
<dt>as_text</dt> 
<dd>The as_text method returns text which is a layed-out dot / neato / twopi / circo / fdp format file.  <pre>  print $g-&gt;as_text;
  # prints out something like:
  digraph test {
      node [    label = &quot;\N&quot; ];
      graph [bb= &quot;0,0,162,134&quot;];
      London [label=London, pos=&quot;33,116&quot;, width=&quot;0.89&quot;, height=&quot;0.50&quot;];
      Paris [label=&quot;City of\nlurve&quot;, pos=&quot;33,23&quot;, width=&quot;0.92&quot;, height=&quot;0.62&quot;];
      New_York [label=&quot;New York&quot;, pos=&quot;123,23&quot;, width=&quot;1.08&quot;, height=&quot;0.50&quot;];
      London -&gt; Paris [pos=&quot;e,27,45 28,98 26,86 26,70 27,55&quot;];
      London -&gt; New_York [label=Far, pos=&quot;e,107,40 49,100 63,85 84,63 101,46&quot;, lp=&quot;99,72&quot;];
      Paris -&gt; London [pos=&quot;s,38,98 39,92 40,78 40,60 39,45&quot;];
  }
    </pre> </dd> 
<dt>as_ps</dt> 
<dd>Returns a string which contains a layed-out PostScript-format file.  <pre>  print $g-&gt;as_ps;
    </pre> </dd> 
<dt>as_hpgl</dt> 
<dd>Returns a string which contains a layed-out HP pen plotter-format file.  <pre>  print $g-&gt;as_hpgl;
    </pre> </dd> 
<dt>as_pcl</dt> 
<dd>Returns a string which contains a layed-out Laserjet printer-format file.  <pre>  print $g-&gt;as_pcl;
    </pre> </dd> 
<dt>as_mif</dt> 
<dd>Returns a string which contains a layed-out FrameMaker graphics-format file.  <pre>  print $g-&gt;as_mif;
    </pre> </dd> 
<dt>as_pic</dt> 
<dd>Returns a string which contains a layed-out PIC-format file.  <pre>  print $g-&gt;as_pic;
    </pre> </dd> 
<dt>as_gd</dt> 
<dd>Returns a string which contains a layed-out GD-format file.  <pre>  print $g-&gt;as_gd;
    </pre> </dd> 
<dt>as_gd2</dt> 
<dd>Returns a string which contains a layed-out GD2-format file.  <pre>  print $g-&gt;as_gd2;
    </pre> </dd> 
<dt>as_gif</dt> 
<dd>Returns a string which contains a layed-out GIF-format file.  <pre>  print $g-&gt;as_gif;
    </pre> </dd> 
<dt>as_jpeg</dt> 
<dd>Returns a string which contains a layed-out JPEG-format file.  <pre>  print $g-&gt;as_jpeg;
    </pre> </dd> 
<dt>as_png</dt> 
<dd>Returns a string which contains a layed-out PNG-format file.  <pre>  print $g-&gt;as_png;
  $g-&gt;as_png(&quot;pretty.png&quot;); # save image
    </pre> </dd> 
<dt>as_wbmp</dt> 
<dd>Returns a string which contains a layed-out Windows BMP-format file.  <pre>  print $g-&gt;as_wbmp;
    </pre> </dd> 
<dt>as_cmap (deprecated)</dt> 
<dd>Returns a string which contains a layed-out HTML client-side image map format file. Use as_cmapx instead.  <pre>  print $g-&gt;as_cmap;
    </pre> </dd> 
<dt>as_cmapx</dt> 
<dd>Returns a string which contains a layed-out HTML HTML/X client-side image map format file. Name and id attributes of map element are set to name of the graph.  <pre>  print $g-&gt;as_cmapx;
    </pre> </dd> 
<dt>as_ismap (deprecated)</dt> 
<dd>Returns a string which contains a layed-out old-style server-side image map format file. Use as_imap instead.  <pre>  print $g-&gt;as_ismap;
    </pre> </dd> 
<dt>as_imap</dt> 
<dd>Returns a string which contains a layed-out HTML new-style server-side image map format file.  <pre>  print $g-&gt;as_imap;
    </pre> </dd> 
<dt>as_vdx</dt> 
<dd>Returns a string which contains a VDX-format (Microsoft Visio) file.  <pre>  print $g-&gt;as_vdx;
    </pre> </dd> 
<dt>as_vrml</dt> 
<dd>Returns a string which contains a layed-out VRML-format file.  <pre>  print $g-&gt;as_vrml;
    </pre> </dd> 
<dt>as_vtx</dt> 
<dd>Returns a string which contains a layed-out VTX (Visual Thought) format file.  <pre>  print $g-&gt;as_vtx;
    </pre> </dd> 
<dt>as_mp</dt> 
<dd>Returns a string which contains a layed-out MetaPost-format file.  <pre>  print $g-&gt;as_mp;
    </pre> </dd> 
<dt>as_fig</dt> 
<dd>Returns a string which contains a layed-out FIG-format file.  <pre>  print $g-&gt;as_fig;
    </pre> </dd> 
<dt>as_svg</dt> 
<dd>Returns a string which contains a layed-out SVG-format file.  <pre>  print $g-&gt;as_svg;
    </pre> </dd> 
<dt>as_svgz</dt> 
<dd>Returns a string which contains a layed-out SVG-format file that is compressed.  <pre>  print $g-&gt;as_svgz;
    </pre> </dd> 
<dt>as_plain</dt> 
<dd>Returns a string which contains a layed-out simple-format file.  <pre>  print $g-&gt;as_plain;
    </pre> </dd>
</dl> <h2>FAQ</h2> <h3>Why do I get error messages like the following?</h3>
<pre>        Error: &lt;stdin&gt;:1: syntax error near line 1
        context: digraph &gt;&gt;&gt;  Graph &lt;&lt;&lt;  {
</pre>
<p>Graphviz reserves some words as keywords, meaning they can't be used as an ID, e.g. for the name of the graph. So, don't do this:</p>

<pre>        strict graph graph{...}
        strict graph Graph{...}
        strict graph strict{...}
        etc...
</pre>
<p>Likewise for non-strict graphs, and digraphs. You can however add double-quotes around such reserved words:</p>

<pre>        strict graph &quot;graph&quot;{...}
</pre>
<p>Even better, use a more meaningful name for your graph...</p>
<p>The keywords are: node, edge, graph, digraph, subgraph and strict. Compass points are not keywords.</p>
<p>See keywords &lt;http://www.graphviz.org/content/dot-language&gt; in the discussion of the syntax of DOT for details.</p> <h3>How do you handle XXE within XML?</h3>
<p>Due to security risks with XXE in XML, Graphviz does not support XML that contains XXE. Thus it automatically prevents external entities being parsed by using the no_xxe option in XML::Twig when calling XML::Twig -&gt; <b>new()</b>. And for this reason also the pre-reqs in Makefile.PL specify XML::Twig V 3.52.</p>
<p>See &lt;https://metacpan.org/pod/release/MIROD/XML-Twig-3.52/Twig.pm#no_xxe&gt;</p> <h2>NOTES</h2>
<p>Older versions of GraphViz used a slightly different syntax for node and edge adding (with hash references). The new format is slightly clearer, although for the moment we support both. Use the new, clear syntax, please.</p> <h2>SEE ALSO</h2>
<p>GraphViz is deprecated in favour of GraphViz2.</p> <h2>Machine-Readable Change Log</h2>
<p>The file Changes was converted into Changelog.ini by Module::Metadata::Changes.</p> <h2>Repository</h2>
<p>&lt;https://github.com/ronsavage/GraphViz&gt;</p> <h2>AUTHOR</h2>
<p>Leon Brocard: &lt;<i>acme@astray.com</i>&gt;.</p>
<p>Current maintainer: Ron Savage <i>&lt;ron@savage.net.au&gt;</i>.</p>
<p>My homepage: &lt;http://savage.net.au/&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2000-4, Leon Brocard</p> <h2>LICENSE</h2>
<p>This module is free software; you can redistribute it or modify it under the Perl License, a copy of which is available at &lt;http://dev.perl.org/licenses/&gt;.</p>
