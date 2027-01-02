---
title: "mcxquery(1)"
name: "mcxquery"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mcxquery/"
description: "mcxquery – compute simple graph statistics"
---

<p>mcxquery – compute simple graph statistics</p> <h2>SYNOPSIS</h2>
<p>mcxquery is not in actual fact a program. This manual page documents the behaviour and options of the mcx program when invoked in mode query. The options -h, --apropos, --version, -set, --nop, -progress &lt;num&gt; are accessible in all mcx modes. They are described in the mcx manual page.</p><p>mcxquery [-abc &lt;fname&gt; (specify label input)] [-imx &lt;fname&gt; (specify matrix input)] [-o &lt;fname&gt; (output file name)] [-tab &lt;fname&gt; (use tab file)] [--node-attr (output node degree and weight attributes)] [-vary-threshold &lt;start/end/step&gt; (analyze graph at similarity cutoffs)] [-vary-knn &lt;start/end/step&gt; (analyze graph for varying k-NN)] [-vary-ceil &lt;start/end/step&gt; (analyze graph for varying ceil reductions)] [--no-legend (do not output explanatory legend)] [--reduce (use reduced matrix)] [--test-metric (test whether graph distance is metric)] [--test-cycle (test whether graph contains cycles)] [-test-cycle &lt;num&gt; (test cycles, report cycles)] [--vary-correlation (analyze graph at correlation cutoffs)] [--clcf (include clustering coefficient analysis)] [--eff (include efficiency criterion)] [-div &lt;num&gt; (cluster size separating value)] [--dim (report native format and dimensions)] [--values (output all arc entries/weights, unsorted)] [--values-sorted (output all entries/weights, sorted)] [-values-hist &lt;nbins|start/end/nbins&gt; (weight histogram)] [-degrees-hist &lt;step&gt; (degrees histogram)] [--output-table (output logical tab separated table without key)] [-t &lt;num&gt; (number of threads to use)] [-icl &lt;fname&gt; (input clustering)] [-tf spec (apply tf-spec to input matrix)] [-h (print synopsis, exit)] [--apropos (print synopsis, exit)] [--version (print version, exit)]</p><h2>DESCRIPTION</h2><p>The default <b>mcxquery</b> output is a list of summary statistics for each node. These are its node degree, the mean, minimum, maximum and median edge weight. If supplied with a clustering, the output will additionally list the cluster size and cluster label for each node.</p>
<p>Additionally, <b>mcxquery</b> can be used to analyse a graph at different similarity cutoffs or at varying parameters of edge reduction strategies such as mutual nearest neighbour reduction. Attributes supplied across different thresholds are the number of connected components, the number of singletons, and statistics (median, average, iqr) on node degrees and edge weights. Typically this is done on a graph constructed using a very permissive threshold. For example, one can create a graph from array expression data using <b>mcxarray</b> with a very low pearson correlation cutoff such as 0.5 Then <b>mcxquery</b> can be used to analyze the graph at increasingly stringent thresholds of 0.50, 0.55, 0.60 .. 0.95.</p>
<p>Other tasks that <b>mcxquery</b> be used for include:</p>
<p> <br/> • Produce a histogram of edge weights. <br/> <br/> <br/> • Produce a histogram of edge node degrees. <br/> <br/> <br/> • Output all edge weights. <br/> <br/> <br/> • Test whether the graph weight encodes a metric (for edge weights that encode distances rather than similarites). <br/> <br/> <br/> • Test whether the graph has a cycle. <br/>
</p> <h2>OPTIONS</h2><p> <br/> <b>-abc</b> &lt;fname&gt; (<i>label input</i>) <br/> The file name for input that is in label format. <br/>
</p>
<p> <br/> <b>-imx</b> &lt;fname&gt; (<i>input matrix</i>) <br/> The file name for input that is in mcl native matrix format. <br/>
</p>
<p> <br/> <b>-o</b> &lt;fname&gt; (<i>output file name</i>) <br/> Set the name of the file where output should be written to. <br/>
</p>
<p> <br/> <b>-tab</b> &lt;fname&gt; (<i>use tab file</i>) <br/> This option causes the output to be printed with the labels found in the tab file. <br/>
</p>
<p> <br/> <b>--dim</b> (<i>report native format and dimensions</i>) <br/> This will report the matrix format (either interchange or binary) and the matrix dimensions. For a graph the two reported dimensions should be equal. <br/>
</p>
<p> <br/> <b>--values</b> (<i>output all entries/weights, unsorted</i>) <br/> <br/> <br/> <b>--values-sorted</b> (<i>output all entries/weights, sorted</i>) <br/> <br/> <br/> <b>-values-hist</b> &lt;start/end/nbins&gt; (<i>output weight histogram</i>) <br/> <br/> <br/> <b>-values-hist</b> &lt;nbins&gt; (<i>output weight histogram</i>) <br/> <br/> <br/> <b>-degrees-hist</b> &lt;nbins&gt; (<i>degrees histogram</i>) <br/> <br/> <br/> These options are fairly self-documenting. The result of both <b>-edges-hist</b> and <b>-degrees-hist</b> is a tab separated table of bin offsets and bin counts. When using <b>-edges-hist</b> <i>&lt;nbins&gt;</i> the program will create a histogram ranging from the smallest to the largest edge weight. <br/>
</p>
<p> <br/> <b>--output-table</b> (<i>output logical tab separated table without key</i>) <br/> This option causes table output such as provided by <b>--vary-correlation</b> to be output in a logical tab-separated format rather than pretty-printed. <br/>
</p>
<p> <br/> <b>-vary-threshold</b> &lt;start/end/nbins&gt; (<i>analyze graphs at similarity cutoffs</i>) <br/> The graph is analysed at different edge weight thresholds, going from <b>&lt;start&gt;</b> to <b>&lt;end&gt;</b> in <b>&lt;nbins&gt;</b> steps. <br/>
</p>
<p> <br/> <b>--vary-correlation</b> (<i>analyze graphs at correlation cutoffs</i>) <br/> This instructs <b>mcxquery</b> to use a threshold list suitable for use with graphs in which the edge weight similarities are correlations. The list starts at 0.2 and ends at 1.0 using increments of 0.05. If a different start or increment is required it can be achieved by using the <b>-vary-threshold</b> option. For example, a start of 0.10 and an increment of 0.02 are obtained by issuing <b>-vary-threshold</b> <b>:.1/1.0/45</b>. <br/>
</p>
<p> <br/> defopt{--no-legend}{do not output explanatory legend} <br/> For a fully parseable output format use <b>--output-table</b>. <br/>
</p>
<p> <br/> <b>--clcf</b> (<i>include clustering coefficient analysis</i>) <br/> <br/> <br/> <b>--eff</b> (<i>include efficiency criterion</i>) <br/> <br/> <br/> These options can be used to compute additional characteristics in the analysis of thresholded graphs with <b>--vary-correlation</b> and <b>-vary-threshold</b>. For large graphs these are relatively time-consuming to compute. More information and a reference for the efficiency criterion can be found in <b>clminfo(1)</b>. <br/>
</p>
<p> <br/> <b>-vary-knn</b> &lt;start/end/step&gt; (<i>analyze graphs for varying k-NN</i>) <br/> <br/> <br/> <b>-vary-ceil</b> &lt;start/end/step&gt; (<i>analyze graphs for varying ceil reductions</i>) <br/> <br/> <br/> <b>--reduce</b> (<i>use reduced matrix</i>) <br/> <br/> <br/> These options cause analysis of a graph as it is subjected to reductions across a range of parameters. Refer to <b>mcxio(5)</b> for a description of these reductions. The analyses starts at the <i>end</i> argument, and progresses towards the <i>start</i> argument using decrements of size <i>step</i>. By default the reduction is always computed relative to the start matrix, i.e. the input matrix after <b>-tf</b> transformations have optionally been applied. Specifying <b>--reduce</b> causes this to change so that each new reduction is calculated relative to the reduction just computed.</p>
<p>For graphs with ties among edge weights it may be useful to use <b>-tf</b> <b>'#tug()'</b>. This will add small perturbations to the edge weights and have the effect of breaking ties. By default perturbations are computed using the cosine between the vectors of neighbours of the two nodes incident to an edge. This can be changed to a random perturbation with <b>-tf</b> <b>'#rug()'</b>. <br/>
</p>
<p> <br/> <b>--test-cycle</b> (<i>test whether graph contains cycles</i>) <br/> <br/> <br/> <b>-test-cycle</b> &lt;num&gt; (<i>test cycles, report cyclees</i>) <br/> <br/> <br/> Test whether the input graph contains cycles. With the second option nodes that are part of a cycle are output, up to a maximum of <i>&lt;num&gt;</i> nodes. Use <i>&lt;num&gt;</i>=<b>-1</b> to output all such nodes. <br/>
</p>
<p> <br/> <b>--test-metric</b> (<i>test whether graph distance is metric</i>) <br/> This tests all possible triangle relationships. <br/>
</p>
<p> <br/> <b>-div</b> &lt;num&gt; (<i>cluster size separating value</i>) <br/> When analyzing graphs at different thresholds with one of the options above, <b>mcxquery</b> reports the percentage of nodes contained in clusters not exceeding a specified size, by default 3. This number can be changed using the <b>-div</b> option. <br/>
</p>
<p> <br/> <b>-tf</b> &lt;tf-spec&gt; (<i>transform input matrix values</i>) <br/> Transform the input matrix values according to the syntax described in <b>mcxio(5)</b>. <br/>
</p>
<p> <br/> <b>-t</b> &lt;num&gt; (<i>number of threads to use</i>) <br/> This has an effect only when using the <b>-vary-knn</b> option, and is only useful on multi-CPU machines. <br/>
</p>
<p> <br/> <b>--node-attr</b> (<i>output node degree and weight attributes</i>) <br/> Output is in the form of a tab separated file. The option <b>-icl</b> can be used in conjunction. <br/>
</p>
<p> <br/> <b>-icl</b> &lt;fname&gt; (<i>input clustering</i>) <br/> Output for each node the size of the cluster it is in. This option can be used in conjunction with <b>--node-attr</b>. <br/>
</p> <h2>SEE ALSO</h2><p><b>mcxio(5)</b>, and <b>mclfamily(7)</b> for an overview of all the documentation and the utilities in the mcl family.</p>
