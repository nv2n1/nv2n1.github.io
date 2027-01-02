---
title: "mclcm(1)"
name: "mclcm"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mclcm/"
description: "mclcm – hierarchical clustering of graphs with mcl"
---

<p>mclcm – hierarchical clustering of graphs with mcl</p> <h2>SYNOPSIS</h2>
<p>mclcm &lt;-|fname&gt; [mclcm-options] [-- "mcl options"*]</p><pre><code>mclcm &lt;-|fname&gt; -a "-I 4 --shadow=vl"
mclcm &lt;-|fname&gt; -a "-I 3" -- "-I 5"
mclcm &lt;-|fname&gt; -a "-I 3" -b1 "" -- "-ph 3 --shadow=vl -I 5"
</code></pre><p>mclcm &lt;-fname&gt; [--contract (contraction mode)] [--dispatch (dispatch mode)] [--integrate (integrate mode)] [--subcluster (subcluster mode)] [-a &lt;opts&gt; (shared mcl options)] [-b1 &lt;opts&gt; (dedicated base 1 mcl options)] [-b2 &lt;opts&gt; (dedicated base 2 mcl options)] [-tf spec (apply tf-spec to input matrix)] [-c &lt;fname&gt; (input clustering)] [-n &lt;num&gt; (iteration limit)] [--root (ensure universe root clustering)] [-cone &lt;fname&gt; (nested cluster stack file)] [-stack &lt;fname&gt; (expanded cluster stack file)] [-coarse &lt;fname&gt; (coarsened graphs file)] [-write (stack,cone,coarse,steps)] [-write-base &lt;fname&gt; (write base matrix)] [-stem &lt;str&gt; (prefix for all outputs)] [--mplex=y/n (write clusterings separately)] [-annot str (dummy annotation option)] [-h (print synopsis, exit)] [--apropos (print synopsis, exit)] [--version (print version, exit)] [-q spec (log levels)] [-z (show default shared options)] [-- "mcl options"*]</p><h2>DESCRIPTION</h2><p>The mclcm options may be followed by a number of trailing arguments. The trailing arguments should be separated from the mclcm options by the separator --<b>.</b> <b>Normally each trailing argument should consist of a set of zero, one, or more mcl arguments</b> <b>enclosed in quotes or double quotes to group them together.</b> <b>These arguments are passed to the successive stages of hierarchical</b> <b>clustering. They are combined with the default options. If an option</b> <b>is specified both in the default options list and in a trailing</b> <b>options list the latter specification overrides the former.</b> <b>When the </b><b>--integrate</b><b> option is specified the trailing arguments</b> <b>must be names of files containing mcl clusterings; see further below.</b> <b></b><b>mclcm</b><b> has four major modes of operation, namely </b><i>contraction</i><b> (default),</b> <b></b><i>integration</i><b>, </b><i>dispatch</i><b>, and </b><i>subcluster</i><b>. Each mode is</b> <b>described a little below. Note though that </b><i>dispatch</i><b> mode is not</b> <b>the best mode to use for hierarchical clustering. It is mostly useful</b> <b>to generate multiple mcl clusterings in a single run.</b></p>
<p>In all modes <b>mclcm</b> will generate a file, by default called <i>mcl.cone</i>. This is a representation of a hierarchical clustering that is particular to mcl. It can be converted to <i>newick</i> format like this:</p>

<pre>         mcxdump -imx-tree mcl.cone --newick -o NEWICKFILE
   OR    mcxdump -imx-tree mcl.cone --newick -o NEWICKFILE -tab TABFILE</pre>
<p>In the last example, TABFILE should be a file containing a mapping from mcl labels to application labels. Refer to <b>mcxio(5)</b> for more information about tab files and mcl input/ouput formats.</p> <h2>OPTIONS</h2><p> <br/> <b>--contract</b> (<i>repeated contraction mode</i>) <br/> This is the default mode of operation. At each successive step of constructing the hierarchy on top of the first level mcl clustering, mclcm uses a matrix derived from the input matrix and the last computed clustering to compute a contracted graph. The contracted graph is a graph where the nodes represent the clusters of the last clustering. The matrix derived from the input graph that is used to construct the contracted graph is called the <i>base matrix</i>. The base matrix can be either the <i>start matrix</i> or the <i>expansion matrix</i>. The <i>start matrix</i> is the input matrix after transformations have been applied to it (if any). The <i>expansion matrix</i> is the first expanded matrix of some mcl process applied to the input graph.</p>
<p>By default the base matrix is constructed from either the start matrix or the expansion matrix obtained from the first mcl process. It is possible to use a start matrix derived from special purpose mcl transformation parameters (such as <b>-ph</b> and <b>-tf</b>) or an expansion matrix derived from a special purpose mcl process. The <b>-b1</b> and <b>-b2</b> parameters provide the interfaces to this functionality.</p>
<p>You are advised to start with a high inflation value for the input graph and to use shadowing, e.g. include --shadow=vl<b> in the</b> <b></b><b>-a</b><b> argument.</b> <b>This generally leads to hierarchies that are better balanced.</b> <b>Shadowing is a transformation where nodes are added to the</b> <b>graph, preventing relatively distant nodes from unwanted chaining.</b> <b>For more information refer to the </b><b>mcl</b><b> manual.</b> <b>The invocations in </b><b>SYNOPSIS</b><b> are a good starting point.</b> <br/>
</p>
<p> <br/> <b>--dispatch</b> (<i>different mcl processes</i>) <br/> In this mode each trailing argument is specified as a set of options to pass to an mcl process. For each trailing argument an mcl process is thus computed. The set of resulting clusterings is integrated into a hierarchy. <br/>
</p>
<p> <br/> <b>--integrate</b> (<i>existing clusterings</i>) <br/> This mode is similar to <i>dispatch</i> mode. The difference is that with this option mclcm simply integrates a set of already existing clusterings. Each trailing argument must be the name of a file containing a clustering. The set of clusterings thus specified is integrated into a hierarchy. <br/>
</p>
<p> <br/> <b>--subcluster</b> (<i>repeated sub-clustering</i>) <br/> In this mode each trailing argument specifies a set of options to pass to an mcl process. The second clustering process is applied to the graph of components induced by the first clustering, resulting in a further subdivision of the first clustering. This approach is repeated with each further trailing argument. With this approach, the first clustering will be the most coarse clustering. Hence, subsequent trailing arguments will typically specify increasingly higher inflation values, pre-inflation values, and optionally more stringent transformation parameters in order to achieve further subdivsions. <br/>
</p>
<p> <br/> <b>-a</b> &lt;opts&gt; (<i>shared mcl options</i>) <br/> Use this to change and/or set the default mcl options for all iterations. Use quotes if necessary. Example of usage: -a &quot;-I 5&quot;. <br/>
</p>
<p> <br/> <b>-b1</b> &lt;opts&gt; (<i>dedicated base 1 mcl options</i>) <br/> This will apply the mcl options <i>opts</i> to the input matrix. The resulting start matrix is used as the base matrix for constructing contracted graphs. <br/>
</p>
<p> <br/> <b>-b2</b> &lt;opts&gt; (<i>dedicated base 2 mcl options</i>) <br/> This will apply the mcl options <i>opts</i> to the input matrix and compute the first iterand of the corresponding mcl process. The first iterand, aka the expansion matrix, is used as the base matrix for constructing contracted graphs. <br/>
</p>
<p> <br/> <b>-tf</b> &lt;tf-spec&gt; (<i>transform input matrix values</i>) <br/> Transform the input matrix values according to the syntax described in <b>mcxio(5)</b>. <br/>
</p>
<p> <br/> <b>-c</b> &lt;fname&gt; (<i>input clustering</i>) <br/> The hierarchical clustering process will be kicked off by the clustering found in <i>&lt;fname&gt;</i>. <br/>
</p>
<p> <br/> <b>-n</b> &lt;num&gt; (<i>iteration limit</i>) <br/> This puts an upper bound to the number of contractions that will be performed. <br/>
</p>
<p> <br/> <b>--root</b> (<i>ensure universe root clustering</i>) <br/> In case the graph consists of different connected components, the last clustering computed by the mclcm process will correspond with those connected components. This option simply adds an artificial clustering where all nodes have been joined into a single cluster. <br/>
</p>
<p> <br/> <b>-cone</b> &lt;fname&gt; (<i>nested cluster stack file</i>) <br/> File to write the nested cluster stack to. The nested cluster stack contains a sequence of clusterings, each written as an MCL matrix. The first (bottom) clustering is a clustering of the nodes in the input graph. Each subsequent clustering is a clustering where the nodes are the clusters of the previous clustering. <b>mcxdump</b> can dump this format if the file name is given as the <b>-imx-stack</b> option. The explanation for the cone/stack discrepancy is simple. To mcxdump the contents are simply a stack of matrices. It does not care whether the stack is cone shaped, cylindrical, or yet another shape. <br/>
</p>
<p> <br/> <b>-stack</b> &lt;fname&gt; (<i>expanded cluster stack file</i>) <br/> File to write the expanded cluster stack to. The expanded cluster stack is similar to the nested cluster stack except that each cluster lists all the nodes in the input graph it contains. <b>mcxdump</b> can dump this format if the file name is given as the <b>-imx-stack</b> option. <br/>
</p>
<p> <br/> <b>-coarse</b> &lt;fname&gt; (<i>coarsened graphs file</i>) <br/> File to write the sequence of coarsened graphs to. Each clustering induces a coarsened graph where the nodes represent the clusters and an edge between two nodes represents the connectivity between the corresponding two clusters. The computation of this connectivity takes into account all edges between the two clusters in in the original graph. <br/>
</p>
<p> <br/> <b>-write</b> &lt;tag&gt; (<i>select output modes</i>) <br/> Use this option to explicitly specify all of the output types you want written in a comma-separated string. <i>&lt;tag&gt;</i> may contain any of the strings <i>stack</i>, <i>cone</i>, <i>coarse</i>, <i>steps</i>. The current default is to write all of these except <i>coarse</i>. The latter dumps the intermediate coarsened (aka contracted) graphs to a single file. <br/>
</p>
<p> <br/> <b>-write-base</b> &lt;fname&gt; (<i>write base matrix</i>) <br/> Write the base matrix to file. This can be useful for debugging expectations. <br/>
</p>
<p> <br/> <b>-stem</b> &lt;str&gt; (<i>prefix for all outputs</i>) <br/> All output files share the same prefix. The default is mcl<i></i> <i>and can be changed with this option.</i> <br/>
</p>
<p> <br/> <b>--mplex</b>=y/n (<i>write clusterings separately</i>) <br/> If turned on each clustering is written in a separate file. The first clustering is written to the file <i>&lt;stem&gt;</i>.3 where <i>&lt;stem&gt;</i> is determined by the <b>-stem</b> option. For each subsequent clustering the index is incremented by two, so clusterings are written to files for which the name ends with an odd index. <br/>
</p>
<p> <br/> <b>-annot</b> str (<i>dummy annotation option</i>) <br/> <b>mclcm</b> writes the command line with which it was invoked to the output file (either of the <i>cone</i> or <i>stack</i> files). Use this option to include any additional information. mclcm does nothing with this option except copying it as just described. <br/>
</p>
<p> <br/> <b>-q</b> spec (<i>log levels</i>) <br/> Set the quiet level. Read <b>tingea.log(7)</b> for syntax and semantics. <br/>
</p>
<p> <br/> <b>-z</b> (<i>show default shared options</i>) <br/> Show the default mcl options. These are used for each mcl invocation as successively applied to the input graph and succeeding contracted graphs. <br/>
</p> <h2>AUTHOR</h2><p>Stijn van Dongen.</p> <h2>SEE ALSO</h2><p><b>mclfamily(7)</b> for an overview of all the documentation and the utilities in the mcl family.</p>
