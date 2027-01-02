---
title: "mcxerdos(1)"
name: "mcxerdos"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mcxerdos/"
description: "mcx_erdos – compute shortest paths in a graph"
---

<p>mcx_erdos – compute shortest paths in a graph</p> <h2>SYNOPSIS</h2>
<p>mcx erdos [options]</p><p>mcxerdos is not in actual fact a program. This manual page documents the behaviour and options of the mcx program when invoked in mode erdos. The options -h, --apropos, --version, -set, --nop, -progress &lt;num&gt; are accessible in all mcx modes. They are described in the mcx manual page.</p><p>mcx erdos [-query &lt;fname&gt; (query input stream)] [-abc &lt;fname&gt; (specify label input)] [-imx &lt;fname&gt; (specify matrix input)] [-tab &lt;fname&gt; (use tab file)] [-o &lt;fname&gt; (output file name)] [--is-directed (input graph is directed)] [--is-undirected (input graph is directed)] [-write-path &lt;fname&gt; (path matrix file)] [-write-step &lt;fname&gt; (step matrix file)] [-h (print synopsis, exit)] [--apropos (print synopsis, exit)] [--version (print version, exit)]</p><h2>DESCRIPTION</h2><p><b>mcx erdos</b> computes shortest paths in graphs. It can read a graph either in label format with <b>-abc</b> or in native format with <b>-imx</b>. It reads pairs of node indices from an input stream, and for each pair outputs a data structure describing the full set of shortest paths between the two nodes. Edge weights are not taken into account, so an edge always represents a unit step size between two nodes irrespective of its weight. A mode to compute shortest paths while taking into account edge weights will be implemented later as <b>mcx dijkstra</b>.</p>
<p>Note that the full set of shortest paths between two nodes in a graph can be described as a directed acyclic graph (DAG), and this is how <b>mcx erdos</b> operates. It is easy to construct graphs and node pairs for which the number of shortest paths between the two nodes becomes exponential in the size of the graph, whereas the lattice description is always garantueed to map to a subset of the graph edge set.</p>
<p>By default it is assumed that the input graph should be treated as undirected. To this end a transformation step is applied to ensure that the graph in memory is undirected. It is possible to compute shortest paths in directed graphs by using <b>--is-directed</b>, and it is possible to omit the transformation step by using <b>--is-undirected</b>. If the latter is specified while the input graph is in native format and in fact directed, results will be erroneous. This could in theory be mitigated by checking that the input graph is undirected. However, the reason to use <b>--is-undirected</b> is simply to increase speed of operation, whereas such a check would be equally expensive as the transformation step that is omitted with <b>--is-undirected</b>.</p>
<p>The input graph/matrix, if specified with the <b>-imx</b> option, has to be in mcl matrix/graph format. You can use label input instead by using the <b>-abc</b> option. Refer to <b>mcxio(5)</b> for a description of these two input formats. By default <b>mcx erdos</b> reads from STDIN <i>and expects matrix format</i>. To specify label input from STDIN use <b>-abc</b> <b>-</b>.</p> <h2>OPTIONS</h2><p> <br/> <b>-query</b> &lt;fname&gt; (<i>query input</i>) <br/> The name for the file from which queries are read. A query consists of two white-space separated node indices or two white-space separated labels. Labels can only be used if either <b>-abc</b> or <b>-tab</b> is specified. <br/>
</p>
<p> <br/> <b>-abc</b> &lt;fname&gt; (<i>label input</i>) <br/> The file name for input that is in label format. <br/>
</p>
<p> <br/> <b>-imx</b> &lt;fname&gt; (<i>input matrix</i>) <br/> The file name for input that is in mcl native matrix format. <br/>
</p>
<p> <br/> <b>-o</b> &lt;fname&gt; (<i>output file name</i>) <br/> The name of the file to write output to. <br/>
</p>
<p> <br/> <b>-tab</b> &lt;fname&gt; (<i>use tab file</i>) <br/> This option causes the output to be printed with the labels found in the tab file. With <b>-abc</b> this option will, additionally, construct a graph only on the labels found in the tab file. If this option is used in conjunction with <b>-imx</b> the tab domain and the matrix domain are required to be identical. <br/>
</p>
<p> <br/> <b>--is-directed</b> (<i>compute directed shortest paths</i>) <br/> The input graph is not transformed and assumed to be directed. Shortest paths are computed taking this into account. <br/>
</p>
<p> <br/> <b>--is-undirected</b> (<i>skip symmetrification step</i>) <br/> The input graph is not transformed and assumed to be undirected. Shortest paths are computed on the assumption that the input is undirected. Use this option only if you are sure the input is undirected and need to have faster execution. <br/>
</p>
<p> <br/> <b>-write-path</b> &lt;fname&gt; (<i>path matrix file</i>) <br/> <br/> <br/> <b>-write-step</b> &lt;fname&gt; (<i>step matrix file</i>) <br/> <br/> <br/> The path matrix enumerates the nodes that take part in all shortest paths. The first list contains those nodes that lie at distance 1 of the source node, the second list contains nodes lying at distance 2, and so on. The step matrix contains all the edges that make up the lattice of shortest paths between the two query nodes. <br/>
</p> <h2>SEE ALSO</h2><p><b>mcxio(5)</b>, and <b>mclfamily(7)</b> for an overview of all the documentation and the utilities in the mcl family.</p>
