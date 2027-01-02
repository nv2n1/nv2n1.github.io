---
title: "mcxdiameter(1)"
name: "mcxdiameter"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mcxdiameter/"
description: "mcx_diameter – compute the diameter of a graph"
---

<p>mcx_diameter – compute the diameter of a graph</p> <h2>SYNOPSIS</h2>
<p>mcx diameter [options]</p><p>mcxdiameter is not in actual fact a program. This manual page documents the behaviour and options of the mcx program when invoked in mode diameter. The options -h, --apropos, --version, -set, --nop, -progress &lt;num&gt; are accessible in all mcx modes. They are described in the mcx manual page.</p><p>mcx diameter [-abc &lt;fname&gt; (specify label input)] [-imx &lt;fname&gt; (specify matrix input)] [-o &lt;fname&gt; (output file name)] [-tab &lt;fname&gt; (use tab file)] [-t &lt;int&gt; (use &lt;int&gt; threads)] [-J &lt;intJ&gt; (a total of &lt;intJ&gt; jobs are used)] [-j &lt;intj&gt; (this job has index &lt;intj&gt;)] [--summary (output diameter and average shortest path length)] [--list (list eccentricity for all nodes)] [-h (print synopsis, exit)] [--apropos (print synopsis, exit)] [--version (print version, exit)]</p><h2>DESCRIPTION</h2><p><b>mcx diameter</b> computes the diameter of a graph. The input graph should be symmetric. Results will be unpredictable for directed graphs. For label input this is irrelevant as <b>mcx diameter</b> will create a symmetric graph from the input.</p>
<p>The input graph/matrix, if specified with the <b>-imx</b> option, has to be in mcl matrix/graph format. You can use label input instead by using the <b>-abc</b> option. Refer to <b>mcxio(5)</b> for a description of these two input formats. By default <b>mcx diameter</b> reads from STDIN <i>and expects matrix format</i>. To specify label input from STDIN use <b>-abc</b> <b>-</b>.</p> <h2>OPTIONS</h2><p> <br/> <b>-abc</b> &lt;fname&gt; (<i>label input</i>) <br/> The file name for input that is in label format. <br/>
</p>
<p> <br/> <b>-imx</b> &lt;fname&gt; (<i>input matrix</i>) <br/> The file name for input that is in mcl native matrix format. <br/>
</p>
<p> <br/> <b>-o</b> &lt;fname&gt; (<i>output file name</i>) <br/> The name of the file to write output to. <br/>
</p>
<p> <br/> <b>-tab</b> &lt;fname&gt; (<i>use tab file</i>) <br/> This option causes the output to be printed with the labels found in the tab file. With <b>-abc</b> this option will, additionally, construct a graph only on the labels found in the tab file. If this option is used in conjunction with <b>-imx</b> the tab domain and the matrix domain are required to be identical. <br/>
</p>
<p> <br/> <b>-t</b> &lt;int&gt; (<i>use &lt;int&gt; threads</i>) <br/> <br/> <br/> <b>-J</b> &lt;intJ&gt; (<i>a total of &lt;intJ&gt; jobs are used</i>) <br/> <br/> <br/> <b>-j</b> &lt;intj&gt; (<i>this job has index &lt;intj&gt;</i>) <br/> <br/> <br/> Computing the diameter of a graph is time-intensive for large graphs. If you have multiple CPUs available consider using as many threads. Additionally it is possible to spread the computation over multiple jobs/machines. These three options are described in the <b>clmprotocols</b> manual page. The following set of options, if given to as many commands, defines three jobs, each running four threads.</p>

<pre>-t 4 -J 3 -j 0 -o out.0
-t 4 -J 3 -j 1 -o out.1
-t 4 -J 3 -j 2 -o out.2</pre>
<p>The output can then be collected with</p>

<pre>mcx collect --add-column -o out.all out.[0-2]</pre>

<p> <br/> <b>--list</b> (<i>list eccentricity for all nodes</i>) <br/> <br/> <br/> <b>--summary</b> (<i>output diameter and average eccentricity</i>) <br/> <br/> <br/> The default mode is <b>--list</b>, which results in output of the eccentricity of all nodes. The eccentricity of a node is the distance to any node that is the furthest away from it. The diameter of a graph is the maximum of the eccentricity taken over all nodes in a graph. In this mode <b>mcx diameter</b> will not output the diameter itself. Use <b>--summary</b> to output just the diameter and the average eccentricity. <br/>
</p> <h2>SEE ALSO</h2><p><b>mcxio(5)</b>, and <b>mclfamily(7)</b> for an overview of all the documentation and the utilities in the mcl family.</p>
