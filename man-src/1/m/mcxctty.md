---
title: "mcxctty(1)"
name: "mcxctty"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mcxctty/"
description: "mcx_ctty – compute betweenness centrality for network nodes or network edges"
---

<p>mcx_ctty – compute betweenness centrality for network nodes or network edges</p> <h2>SYNOPSIS</h2>
<p>mcx ctty [options] [matrix-file]</p><p>mcxctty is not in actual fact a program. This manual page documents the behaviour and options of the mcx program when invoked in mode ctty. The options -h, --apropos, --version, -set, --nop, -progress &lt;num&gt; are accessible in all mcx modes. They are described in the mcx manual page.</p><p>mcx ctty [-abc &lt;fname&gt; (specify label input)] [-imx &lt;fname&gt; (specify matrix input)] [-extent &lt;int&gt; (only consider paths of length at most &lt;int&gt;)] [--edge (compute edge betweenness centrality)] [-o &lt;fname&gt; (output file name)] [-tab &lt;fname&gt; (use tab file)] [-t &lt;int&gt; (use &lt;int&gt; threads)] [-J &lt;intJ&gt; (a total of &lt;intJ&gt; jobs are used)] [-j &lt;intj&gt; (this job has index &lt;intj&gt;)] [-h (print synopsis, exit)] [--apropos (print synopsis, exit)] [--version (print version, exit)]</p><h2>DESCRIPTION</h2><p><b>mcx ctty</b> computes betweenness centrality for all nodes or all edges in a graph, using the between centrality update algorithm from [1]. The program is not yet able to take into account edge weights.</p>
<p>The input graph/matrix, if specified with the <b>-imx</b> option, has to be in mcl matrix/graph format. You can use label input instead by using the <b>-abc</b> option. Refer to <b>mcxio(5)</b> for a description of these two input formats. By default <b>mcx diameter</b> reads from STDIN <i>and expects matrix format</i>. To specify label input from STDIN use <b>-abc</b> <b>-</b>.</p> <h2>OPTIONS</h2><p> <br/> <b>-abc</b> &lt;fname&gt; (<i>label input</i>) <br/> The file name for input that is in label format. <br/>
</p>
<p> <br/> <b>-imx</b> &lt;fname&gt; (<i>input matrix</i>) <br/> The file name for input. STDIN is assumed if not specified. <br/>
</p>
<p> <br/> <b>-o</b> &lt;fname&gt; (<i>output file name</i>) <br/> The name of the file to write output to. <br/>
</p>
<p> <br/> <b>-extent</b> &lt;int&gt; (<i>only consider paths of length at most &lt;int&gt;</i>) <br/> This option will lead to different results. Results will still be informative however, being representative for the local context in which nodes reside. It does probably not make sense to use values smaller than four or five. <br/>
</p>
<p> <br/> <b>--edge</b> (<i>compute edge betweenness centrality</i>) <br/> The output will be a matrix rather than a labeled list of values. If the program is split into multiple jobs with the <b>-j</b> and <b>-J</b> options, the resulting outputs have to be collated using mcx collect --add-matrix<b> followed by the respective</b> <b>output file names for each of the jobs.</b> <br/>
</p>
<p> <br/> <b>-tab</b> &lt;fname&gt; (<i>use tab file</i>) <br/> This option causes the output to be printed with the labels found in the tab file. With <b>-abc</b> this option will, additionally, construct a graph only on the labels found in the tab file. If this option is used in conjunction with <b>-imx</b> the tab domain and the matrix domain are required to be identical. <br/>
</p>
<p> <br/> <b>-t</b> &lt;int&gt; (<i>use &lt;int&gt; threads</i>) <br/> <br/> <br/> <b>-J</b> &lt;intJ&gt; (<i>a total of &lt;intJ&gt; jobs are used</i>) <br/> <br/> <br/> <b>-j</b> &lt;intj&gt; (<i>this job has index &lt;intj&gt;</i>) <br/> <br/> <br/> Computing centrality scores in a graph is time-intensive for large graphs. If you have multiple CPUs available consider using as many threads. Additionally it is possible to spread the computation over multiple jobs/machines. These three options are described in the <b>clmprotocols</b> manual page. The following set of options, if given to as many commands, defines three jobs, each running four threads.</p>

<pre>-t 4 -J 3 -j 0 -o out.0
-t 4 -J 3 -j 1 -o out.1
-t 4 -J 3 -j 2 -o out.2</pre>
<p>For node centrality (the default mode) the output can then be collected with</p>

<pre>mcx collect --add-column -o out.all out.[0-2]</pre>
<p>For edge centrality (invoked with <b>--edge</b>) the output should be collected with</p>

<pre>mcx collect --add-matrix -o out.all out.[0-2]</pre>
<p>This collection step is only necessary if the <b>-J</b> was used with a value greater than one. In particular, if threads were used but jobs were not, there will be a single output corresponding to the end result. <br/>
</p> <h2>REFERENCES</h2><p>[1] Ulrik Brandes, <i>A Faster Algorithm for Betweenness Centrality</i>. Journal of Mathematical Sociology 25(2): 163-177, (2001). http://citeseerx.ist.psu.edu/viewdoc/summary?doi=10.1.1.11.2024</p> <h2>SEE ALSO</h2><p><b>mcxio(5)</b>, and <b>mclfamily(7)</b> for an overview of all the documentation and the utilities in the mcl family.</p>
