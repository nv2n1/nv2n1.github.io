---
title: "plot-llstat(8)"
name: "plot-llstat"
section: "8"
letter: "p"
url: "/docs/linux/man/8-plot-llstat/"
description: "plot-llstat – plot Lustre statistics"
---

<p>plot-llstat – plot Lustre statistics</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>plot-llstat</code></td> <td><i>RESULTS_FILENAME</i> [<i>PARAMETER_INDEX</i>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <b>plot-llstat</b> script is used to generate csv file and instructions files for gnuplot from the output of <b>llstat</b>. Since <b>llstat</b> is generic in nature, <b>plot-llstat</b> is also a generic script.</p>
<p><i>parameter_index</i> can be 1 for count per interval, 2 for count per second (default), or 3 for total count.</p>
<p>plot-llstat script creates dat(csv) file using number of operations specified by the user. Number of operations equals to number of columns in csv file. And values in those columns are equals to the corresponding value of the <i>PARAMETER_INDEX</i> parameter from the output file.</p>
<p><b>plot-llstat</b> also creates .scr file that contains instructions for gnuplot to plot the graph. After generating .dat and .scr files <b>plot-llstat</b> invokes <b>gnuplot</b> to display graph.</p> <h2>EXAMPLES</h2>
<pre>llstat -i2 -g -c lustre-OST0000 &gt; log
plot-llstat log 3
</pre> <h2>AVAILABILITY</h2>
<p><b>plot-llstat</b> is part of the <b>lustre</b>(7) filesystem package since release 1.4.0</p> <h2>SEE ALSO</h2>
<p><b>llstat</b>(8)</p>
