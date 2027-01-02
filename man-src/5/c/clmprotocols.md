---
title: "clmprotocols(5)"
name: "clmprotocols"
section: "5"
letter: "c"
url: "/docs/linux/man/5-clmprotocols/"
description: "clmprotocols – Work flows and protocols for mcl and friends"
---

<p> <br/> <br/> 1. NAME <br/> <br/> <br/> <br/> 2. DESCRIPTION <br/> <br/> <br/> <br/> 3. Network representation <br/> <br/> <br/> <br/> 4. Loading large networks <br/> <br/> <br/> <br/> 5. Converting between formats <br/> <br/> <br/> <br/> 6. Using threading and job dispatching <br/> <br/> <br/> <br/> 7. Clustering similarity graphs encoded in BLAST results <br/> <br/> <br/> <br/> 8. Clustering expression data <br/> <br/> <br/> <br/> 9. Reducing node degrees in the graph <br/> <br/> <br/> <br/> 10. SEE ALSO <br/> <br/> <br/> <br/> 11. AUTHOR <br/>
</p> <h2>NAME</h2><p>clmprotocols - Work flows and protocols for mcl and friends</p> <h2>DESCRIPTION</h2><p>A guide to doing analysis with mcl and its helper programs.</p> <h2>Network representation</h2><p>The clustering program <b>mcl</b> expects the name of file as its first argument. If the <b>--abc</b> option is used, the file is assumed to adhere to a simple format where a network is specified edge by edge, one line and one edge at a time. Each line describes an edge as two labels and a numerical value, all separated by white space. The labels and the value respectively identify the two nodes and the edge weight. The format is called ABC-format, where 'A' and 'B' represent the two labels and 'C' represents the edge weight. The latter is optional; if omitted the edge weight is set to one. If ABC-format is used, the output is returned as a listing of clusters, each cluster given as a line of white-space separated labels.</p>
<p>MCL can also utilize a second representation, which is a stringent and unambiguous format for both input and output. This is called <i>matrix format</i> and it is required when using other programs in the mcl suite, for example when comparing and analysing clusterings using <b>clm(1)</b> or when extracting and transforming networks using <b>mcx(1)</b>. Native mode (matrix format) is entered simply by <i>not</i> specifying <b>--abc</b>.</p>
<p>The recommended approach using <b>mcl</b> is to convert an external format to ABC-format. The program <b>mcxload(1)</b> reads the latter and creates a native network file and a dictionary file that maps network nodes to labels. All applications in the MCL suite, including <b>mcl</b> itself, can read this native network file format. Label output can be obtained using <b>mcxdump(1)</b>. The workflow is thus:</p>

<pre>   #  External format has been converted to file data.abc (abc format)
   mcxload -abc data.abc --stream-mirror -write-tab data.tab -o data.mci  
   mcl data.mci -I 1.4
   mcl data.mci -I 2
   mcl data.mci -I 4
   mcxdump -icl out.data.mci.I14 -tabr data.tab -o dump.data.mci.I14
   mcxdump -icl out.data.mci.I20 -tabr data.tab -o dump.data.mci.I20
   mcxdump -icl out.data.mci.I40 -tabr data.tab -o dump.data.mci.I40</pre>
<p>In this example the cluster output is stored in native format and dumped to labels using mcxdump. The stored output can now be used to learn more about the clusterings. An example is the following, where <b>clm(1)</b> is applied in mode <b>dist</b> to gauge the distance between different clusterings.</p>

<pre>   clm dist --chain out.data.mci.I{14,20,40}</pre>
 <h2>Loading large networks</h2><p>If you deal with very large networks (say with hundreds of millions of edges), it is recommended to use binary format (cf <b>mcxio(5)</b>). This is simply achieved by adding --write-binary<b> to the mcxload</b> <b>command line. The resulting file is no longer human-readable but</b> <b>will be faster to read by a factor between ten- or twenty-fold</b> <b>compared to standard MCL-edge network format, and a factor around fifty-fold</b> <b>compared to label format.</b> <b>All MCL-edge programs are able to read binary format, and speed</b> <b>of reading will be somewhere in the order of millions of edges</b> <b>per second, compared to, for example, roughly 100K edges</b> <b>per second for label format.</b></p>
<p>Memory usage for mcxload can be lowered by replacing the option --stream-mirror<b> with -ri max</b>.</p> <h2>Converting between formats</h2><p><b>Converting label format to tabular format</b> <br/> Label format, two or three (including weight) columns:</p>

<pre>   mcxload -abc data.abc --stream-mirror -write-tab data.tab -o data.mci
   mcxdump -imx data.mci -tab data.tab --dump-table</pre>
<p>Simple Interaction File (SIF) format:</p>

<pre>   mcxload -sif data.sif --stream-mirror -write-tab data.tab -o data.mci
   mcxdump -imx data.mci -tab data.tab --dump-table</pre>
<p>These two examples are very similar, and differ only in the way the input to <b>mcxload</b> is specified.</p> <h2>Using threading and job dispatching</h2><p>The programs <b>mcxarray</b>, <b>mcx clcf</b>, <b>mcx ctty</b>, <b>mcx diameter</b> and <b>clm info2</b> can all make use of both threading and job dispatching. The clustering program <b>mcl</b> can only use threading.</p>
<p>Instructing these programs to use threads is easy. It just requires supplying <b>-t</b> <b>&lt;num&gt;</b>, e.g. use <b>-t</b> <b>4</b> to generate four threads. It is only sensible to use &lt;num&gt;<b> threads on a machine that has at least &lt;num&gt;</b> CPUs. It is additionally recommended that a threaded program has exclusive access to those CPUs and does not have to contend with other jobs.</p>
<p>For the afore-mentioned programs it is additionally possible to split the computational load over multiple machines. If &lt;N&gt;<b> machines are available then &lt;N&gt;</b> jobs should be started. Each job should have an identical parameter <b>-J</b> <b>N</b> (e.g. <b>-J</b> <b>10</b>), and varying parameters <b>-j</b> <b>0</b>, <b>-j</b> <b>1</b>, ... <b>-j</b> <b>N-1</b> (e.g. <b>-j</b> <b>9</b>). It is possible to use threads in each individual job, but the number of threads should be identical across all jobs issued. Output should typically be directed using a convention such as <b>-o</b> <b>out.0</b>, <b>-o</b> <b>out.1</b>, ... <b>-o</b> <b>out.9</b>.</p>
<p>After all jobs have finished the outputs must be combined to form the final answer. The manner in which this is done is dependent on the program used. With the example output above this would be done as follows. It can be seen that <b>clm info2</b> is not yet supported by <b>mcx collect</b> and requires somewhat idiosyncratic processing.</p>

<pre>   # mcx diameter:
      mcx collect --add-column -o out.diameter out.{0,1,2,3,4,5,6,7,8,9}
   # mcx ctty:
      mcx collect --add-column -o out.ctty out.{0,1,2,3,4,5,6,7,8,9}
   # mcx clcf:
      mcx collect --add-column -o out.clcf out.{0,1,2,3,4,5,6,7,8,9}
   # mcxarray:
      mcx collect --add-matrix -o out.ctty out.{0,1,2,3,4,5,6,7,8,9}
   # clm info2:
      clxdo add_table out.{0,1,2,3,4,5,6,7,8,9} &gt; out.info2</pre>
 <h2>Clustering similarity graphs encoded in BLAST results</h2><p>A specific instance of the workflow above is the clustering of proteins based on their sequence similarities. In the most typical scenario the external format is BLAST output, which needs to be transformed to ABC format. In the examples below the input is in columnar blast format obtained with the blast -m8 option. It requires a version of <b>mcl</b> at least as recent as 09-061<b>.</b> <b>First we create an ABC-formatted file using the external columnar BLAST</b> <b>format, which is assumed to be in a file called seq.cblast</b>.</p>

<pre>   cut -f 1,2,11 seq.cblast &gt; seq.abc</pre>
<p>The columnar format in the file seq.cblast<b> has, for a given BLAST hit,</b> <b>the sequence labels in the first two columns and the asssociated E-value in</b> <b>column 11. It is parsed by the standard UNIX <a href="/docs/linux/man/1-cut/">cut</a>(1) utility. The format</b> <b>must have been created with the BLAST -m8 option so that no comment lines</b> <b>are present. Alternatively these can be filtered out using grep.</b> <b>The newly created seq.abc</b> file is loaded by <b>mcxload(1)</b>, which writes both a network file seq.mci<b> and a dictionary</b> <b>file seq.tab</b>.</p>

<pre>   mcxload -abc seq.abc --stream-mirror --stream-neg-log10 -stream-tf 'ceil(200)'
         -o seq.mci -write-tab seq.tab</pre>
<p>The --stream-mirror<b> option ensures that the resulting network will be</b> <b>undirected, as recommended when using </b><b>mcl</b><b>. Omitting this option would</b> <b>result in a directed network as BLAST E-values generally differ between two</b> <b>sequences. The default course of action for </b><b>mcxload(1)</b><b> is to use the</b> <b>best value found between a pair of labels. The next option,</b> <b>--abc-neg-log10</b><b> transforms the numerical values in the input (the BLAST</b> <b>E-values) by taking the logarithm in base 10 and subsequently negating the</b> <b>sign. Finally, the transformed values are capped so that any E-value below</b> <b>1e-200 is set to a maximum allowed edge weight of 200.</b></p>
<p>To obtain clusterings from seq.mci<b> and seq.tab</b> one has two choices. The first is to generate an abstract clustering representation and from that obtain the label output, as follows. Below the <b>-o</b> option is not used, so mcl will create meaningful and unique output names by itself. The default way of doing this is to preprend the prefix out.<b> and to append a suffix encoding the inflation value</b> <b>used, with inflation encoded using two digits of precision and the decimal</b> <b>separator removed.</b></p>

<pre>   mcl seq.mci -I 1.4
   mcl seq.mci -I 2
   mcl seq.mci -I 4
   mcl seq.mci -I 6
   mcxdump -icl out.seq.mci.I14 -tabr seq.tab -o dump.seq.mci.I14
   mcxdump -icl out.seq.mci.I20 -tabr seq.tab -o dump.seq.mci.I20
   mcxdump -icl out.seq.mci.I40 -tabr seq.tab -o dump.seq.mci.I40
   mcxdump -icl out.seq.mci.I60 -tabr seq.tab -o dump.seq.mci.I60</pre>
<p>Now the file out.seq.tab.I14<b> and its associates can be used for example</b> <b>to compute the distances between the encoded clusterings with</b> <b></b><b>clm dist</b><b>, to compute a set of strictly reconciled nested clusterings</b> <b>with </b><b>clm order</b><b>, or to compute an efficiency criterion with</b> <b></b><b>clm info</b><b>.</b></p>
<p>Alternatively, label output can be obtained directly from <b>mcl</b> as follows.</p>

<pre>   mcl seq.mci -I 1.4  -use-tab seq.tab
   mcl seq.mci -I 2  -use-tab seq.tab
   mcl seq.mci -I 4  -use-tab seq.tab
   mcl seq.mci -I 6  -use-tab seq.tab</pre>
 <h2>Clustering expression data</h2><p>The clustering of expression data constitutes another workflow. In this case the external format usually is a tabular file format containing labels for genes or probes and numerical values measuring the expression values or fold changes across a series of conditions or experiments. Such tabular files can be processed by <b>mcxarray(1)</b>, which comes installed with <b>mcl</b>. The program computes correlations (either Pearson or Spearmann) between genes, and creates an edge between genes if their correlation exceeds the specified cutoff. From this <b>mcxarray(1)</b> creates both a network file and a dictionary file. In the example below, the file expr.data<b> is</b> <b>in tabular format with one row of column headers (e.g. tags for</b> <b>experiments) and one column of row identifiers (e.g. probe or gene identifiers).</b></p>

<pre>   mcxarray -data expr.data -skipr 1 -skipc 1 -o expr.mci -write-tab expr.tab --pearson -co 0.7 -tf 'abs(),add(-0.7)'
   </pre>
<p>This uses the Pearson correlation, ignoring values below 0.7. The remaining values in the interval [0.7-1]<b> are remapped to the interval</b> <b>[0-0.3]</b>. This is recommended so that the edge weights will have increased contrast between them, as <b>mcl</b> is affected by relative differences (ratios) between edge weights rather than absolute differences. To illustrate this, values 0.75 and 0.95 are mapped to 0.05 and 0.25, with respective ratios 0.79 and 0.25. The network file expr.mci<b> and the dictionary file expr.tab</b> can now be used as before.</p>
<p>It is possible to investigate the effect of the correlation cutoff as follows. First a network is generated at a very low threshold, and this network is analysed using <b>mcxquery</b>.</p>

<pre>   mcxarray -data expr.data -skipr 1 -skipc 1 -o expr20.mcx --write-binary --pearson -co 0.2 -tf 'abs()'
   mcx query -imx expr20.mcx --vary-correlation
   </pre>
<p>The output is in a tabular format describing the properties of the network at increasing correlation thresholds. Examples are the size of the biggest component, the number of orphan nodes (not connected to any other node), and the mean and median node degrees. A good way to choose the cutoff is to balance the number of singletons and the median node degree. Both should preferably not be too high. For example the number of orphan nodes should be less than ten percent of the total number of nodes, and the median node degree should be at most one hundred neighbours.</p> <h2>Reducing node degrees in the graph</h2><p>A good way to lower node degrees in a network is to require that an edge is among the best <i>k</i> edges (those of highest weight) for <i>both</i> nodes incident to the edge, for some value of <i>k</i>. This is achieved by using knn(k)<i> in the argument to the </i><b>-tf</b><i> option to</i> <i>mcl or </i><b>mcx alter</b><i>.</i> <i>To give an example, a graph was formed on translations in Ensembl release 57 on 2.6M nodes.</i> <i>The similarities were obtained from BLAST scores,</i> <i>leading to a graph with a total edge count of 300M, with</i> <i>best-connected nodes of degree respectively</i> <i>11148, 9083, 9070, 9019 and 8988, and with mean node degree 233.</i> <i>These degrees are unreasonable.</i> <i>The graph was subjected to </i><b>mcx query</b><i> to investigate the effect of</i> <i>varying k-NN parameters. A good heuristic is to choose a value</i> <i>that does not significantly change the number of singletons in the input graph.</i> <i>In the example it meant that </i><b>-tf</b><i> </i><b>'knn(160)'</b><i> was feasible, leading</i> <i>to a mean node degree of 98.</i></p>
<p>A second approach to reduce node degrees is to employ the <b>-ceil-nb</b> option. This ranks nodes by node degree, highest first. Nodes are considered in order of rank, and edges of low weight are removed from the graph until a node satisfies the node degree threshold specified by <b>-ceil-nb</b>.</p>
 <h2>SEE ALSO</h2><p><b>mcxio(5)</b>.</p> <h2>AUTHOR</h2><p>Stijn van Dongen.</p>
