---

title: "ragraph(1)"
name: "ragraph"
section: "1"
letter: "r"
url: "/docs/linux/man/1-ragraph/"
description: "ragraph – graph argus(8) data."
---

<p><b>ragraph</b> - graph <b><a href="/docs/linux/man/8-argus/">argus</a>(8)</b> data.</p> <h2>SYNOPSIS</h2>
<pre><code>ragraph metric [object] [-M mode] [options] [raoptions] [-- filter-expression]</code></pre><h2>DESCRIPTION</h2>
<p><b>Ragraph</b> reads <b><a href="/docs/linux/man/8-argus/">argus</a>(8)</b> data from an <i>argus-file</i>, and graphs fields of interest from matching argus flow activity records. You must specify the metric(s), the flow object/identifier(s) and the time granularity required for the graph. Standard raoptions are available to filter input and specify the time range of interest, and graphing options are provided to specify x and y axis labels, titles, upper and lower range limits, and plot sizes. Support for logorithmic scaling, object stacking, and split graphing are provided to provide some flexibility in the graphs you can produce.</p>
<p><b>Ragraph</b> supports graphing most metrics that are available in argus data, including, bytes, packet counts, average duration, loss, jitter, load, and rate. These metrics can be graphed in association with flow identifiers, such as source or destination address, network address, source identifier, protocol, port numbers, services, vlan id, mpls tag, ttl, and tos values. Currently, there are limits to the number of metrics and objects that can be graphed at one time, so assume that <b>ragraph</b> is a simple graphing tool.</p>
<p>By default <b>ragraph</b> writes its output to ragraph.png, in the current directory. Use the '-w' raoption to specify an alternate output filename.</p>
<p><b>Ragraph</b> is implemented as a perl script front-end to the routine <b>rabins</b> and rrd-tool, which is used to generate PNG formatted graphs. As a result <b>ragraph</b> supports all the raoption and most of the options to the rrd-tool graphing functions.</p>
 <h2>RA OPTIONS</h2>
<p>Ragraph, like all ra based clients, supports a number of <b>ra options</b> including filtering of input argus records through a terminating filter expression, and specifying an output filename using the -w option.</p>
<p>See <b><a href="/docs/linux/man/1-ra/">ra</a>(1)</b> for a complete description of <b>ra options</b>.</p>
 <h2>RRDTOOL GRAPH OPTIONS</h2>
<p>Ragraph, when using rrdtool as the graphing backend, will pass rrdgraph specific options to the appropriate rrdtool module. These are the specific rrdtool options that are supported.</p> <h2>Appearance</h2>
<dl> 
<dt><b>-fill</b></dt> 
<dd>Turn off area fill.</dd> 
<dt><b>-stack</b></dt> 
<dd>Turn off data stacking.</dd> 
<dt><b>-split</b></dt> 
<dd>Turn off axis splitting for src/dst(in/out) traffic.</dd> 
<dt><b>-invert</b></dt> 
<dd>Invert a split graph, so that src and dest data are flipped.</dd> 
<dt><b>-rigid</b></dt> 
<dd>Pass rrdtool rigid parameter to rrdgraph.</dd>
</dl> <h2>Labels</h2>
<dl> 
<dt><b>-title string</b></dt> 
<dd>Specify a graph title.</dd> 
<dt><b>-vertical-label string</b></dt> 
<dd>Specify a vertically placed yaxis label.</dd>
</dl> <h2>Size</h2>
<dl> 
<dt><b>-height pixels</b></dt> 
<dd>Specify height in pixels for the graph (275 pixels)</dd> 
<dt><b>-width pixels</b></dt> 
<dd>Specify width in pixels for the graph (800 pixels)</dd> 
<dt><b>-only-graph</b></dt> 
<dd>Generate only the graph with out any borders, title, labels, legend.</dd>
</dl> <h2>Limits</h2>
<dl> 
<dt><b>-upper value</b></dt> 
<dd>Specify upper bounds for graphing data (automatic).</dd> 
<dt><b>-lower value</b></dt> 
<dd>Specify lower bounds for graphing data (automatic). When data is split, you need to specify the value as a negative number.</dd> 
<dt><b>-alt-autoscale</b></dt> 
 
<dt><b>-alt-autoscale-max</b></dt> 
<dd>Use rrdtool alternate y-axis autoscale algorithm. See rrdgraph manpage for information.</dd> 
<dt><b>-no-gridfit</b></dt> 
<dd>Disable rrdtool grid scale modification strategies. See rrdgraph manpage for information.</dd>
</dl> <h2>Grid</h2>
<dl> 
<dt><b>-x-grid GTM:GST:MTM:MST:LTM:LST:LPR:LFM | none</b></dt> 
<dd>Modify rrdtool x-axis label definition. See rrdgraph manpage for information.</dd> 
<dt><b>-y-grid 'grid step:label factor' | none</b></dt> 
<dd>Modify rrdtool y-axis label definition. The use of ' is important to parsing the option correctly. See rrdgraph manpage for information.</dd> 
<dt><b>-alt-y-grid</b></dt> 
<dd>Modify rrdtool default y-grid behavior. See rrdgraph manpage for information.</dd> 
<dt><b>-log</b></dt> 
<dd>Use logarithmic scale for y-axis.</dd> 
<dt><b>-units-exponent value</b></dt> 
<dd>Set the 10** exponent scaling of the y-axis. See rrdgraph manpage for information.</dd> 
<dt><b>-units-length value</b></dt> 
<dd>Set the width of the y-axis border. See rrdgraph manpage for information.</dd> 
<dt><b>-units=si</b></dt> 
<dd>Turn off expoenential notation for logarithmic graphs. See rrdgraph manpage for information.</dd>
</dl> <h2>Miscellaneous</h2>
<dl> 
<dt><b>-imginfo printfstr</b></dt> 
<dd>Adds img information to the graph. See rrdgraph manpage for information.</dd> 
<dt><b>-zoom factor</b></dt> 
<dd>Zoom the graphics by the given factor. See rrdgraph manpage for information.</dd> 
<dt><b>-font FONTTAG:size:[font]</b></dt> 
<dd>Modify rrdgraph default font. See rrdgraph manpage for information.</dd> 
<dt><b>-font-render-mode {normal,light,mono}</b></dt> 
<dd>Modify rrdgraph font smoothing strength. See rrdgraph manpage for information.</dd> 
<dt><b>-font-smoothing-threshold size</b></dt> 
<dd>Modify rrdgraph font smoothing font size. See rrdgraph manpage for information.</dd> 
<dt><b>-slope-mode</b></dt> 
<dd>Modify rrdgraph slope-mode option. See rrdgraph manpage for information.</dd> 
<dt><b>-no-legend</b></dt> 
<dd>Supress generation of the legend.</dd> 
<dt><b>-watermark string</b></dt> 
<dd>Adds the given string as a watermark. See rrdgraph manpage for information.</dd> 
<dt><b>-norrdwmark</b></dt> 
<dd>Disables the default rrdtool watermark from appearing on the graph.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>To graph the total load for the data in an <i>argus-file</i> argus.data at 10 second intervals:</p> <pre><b>ragraph bytes -M 10s -r argus.data -title &quot;Total Load&quot;</b></pre> <p>To graph the rate (pkt/sec) on a destination port basis for the data from a specific probe in an <i>argus-file</i> argus.data at 1 minute intervals:</p> <pre><b>ragraph bytes dport -M 1m -r argus.data - srcid 192.168.0.10</b></pre>  <h2>COPYRIGHT</h2>
<p>Copyright (c) 2000-2024 QoSient. All rights reserved.</p> <h2>AUTHORS</h2>
<pre>Carter Bullard (carter@qosient.com).</pre> <h2>SEE ALSO</h2>
<p><b>rrdtool</b>http://oss.oetiker.sh/rrdtool <b>ragraph</b>(5), <b><a href="/docs/linux/man/1-ra/">ra</a></b>(1), <b><a href="/docs/linux/man/5-rarc/">rarc</a></b>(5), <b><a href="/docs/linux/man/8-argus/">argus</a></b>(8)</p>
