---
title: "graphs.cfg(5)"
name: "graphs-cfg"
section: "5"
letter: "g"
url: "/docs/linux/man/5-graphs-cfg/"
description: "graphs.cfg – Configuration of the showgraph CGI"
---

<p>graphs.cfg – Configuration of the showgraph CGI</p>
 <h2>SYNOPSIS</h2>
<pre><code>$XYMONHOME/etc/graphs.cfg</code></pre><h2>DESCRIPTION</h2>
<p><i>showgraph.cgi(1)</i> uses the configuration file $XYMONHOME/etc/graphs.cfg to build graphs from the RRD files collected by Xymon.</p>
 <h2>FILE FORMAT</h2>
<p>Each definition of a graph type begins with a &quot;[SERVICE]&quot; indicator, this is the name passed as the &quot;service&quot; parameter to <i>showgraph.cgi(1).</i> If the service name passed to showgraph.cgi is not found, it will attempt to match the service name to a graph via the TEST2RRD environment variable. So calling showgraph.cgi with &quot;service=cpu&quot; or &quot;service=la&quot; will end up producing the same graph.</p>
<p>A graph definition needs to have a TITLE and a YAXIS setting. These are texts shown as the title of the graph, and the YAXIS heading respectively. (The X-axis is always time-based).</p>
<p>If a fixed set of RRD files are used for the graph, you just write those in the RRDtool definitions. Note that Xymon keeps all RRD files for a host in a separate directory per host, so you need not worry about the hostname being part of the RRD filename.</p>
<p>For graphs that use multiple RRD files as input, you specify a filename pattern in the FNPATTERN statement, and optionally a pattern of files to exclude from the graph with EXFNPATTERN (see &quot;[tcp]&quot; for an example). When FNPATTERN is used, you can use &quot;@RRDFN@&quot; in the RRDtool definitions to pick up each filename. &quot;@RRDIDX@&quot; is an index (starting at 0) for each file in the set. &quot;@RRDPARAM@&quot; contains the first word extracted from the pattern of files (see e.g. &quot;[memory]&quot; how this is used). &quot;@COLOR@&quot; picks a new color for each graph automatically.</p>
<p>The remainder of the lines in each definition are passed directly to the RRDtool rrd_graph() routine.</p>
<p>The following is an example of how the &quot;la&quot; (cpu) graph is defined. This is a simple definition that uses a single RRD-file, la.rrd:</p>
<p>[la] <br/> TITLE CPU Load <br/> YAXIS Load <br/> DEF:avg=la.rrd:la:AVERAGE <br/> CDEF:la=avg,100,/ <br/> AREA:la#00CC00:CPU Load Average <br/> GPRINT:la:LAST: %5.1lf (cur) <br/> GPRINT:la:MAX: %5.1lf (max) <br/> GPRINT:la:MIN: %5.1lf (min) <br/> GPRINT:la:AVERAGE: %5.1lf (avg)\n</p>

<p>Here is an example of a graph that uses multiple RRD-files, determined automatically at run-time via the FNPATTERN setting. Note how it uses the @RRDIDX@ to define a unique RRD parameter per input-file, and the @COLOR@ and @RRDPARAM@ items to pick unique colors and a matching text for the graph legend:</p>
<p>[disk] <br/> FNPATTERN disk(.*).rrd <br/> TITLE Disk Utilization <br/> YAXIS % Full <br/> DEF:p@RRDIDX@=@RRDFN@:pct:AVERAGE <br/> LINE2:p@RRDIDX@#@COLOR@:@RRDPARAM@ <br/> -u 100 <br/> -l 0 <br/> GPRINT:p@RRDIDX@:LAST: %5.1lf (cur) <br/> GPRINT:p@RRDIDX@:MAX: %5.1lf (max) <br/> GPRINT:p@RRDIDX@:MIN: %5.1lf (min) <br/> GPRINT:p@RRDIDX@:AVERAGE: %5.1lf (avg)\n</p>
 <h2>ADVANCED GRAPH TITLES</h2>
<p>Normally the title of a graph is a static text defined in the graphs.cfg file. However, there may be situations where you want to use different titles for the same type of graph, e.g. if you are incorporating RRD files from MRTG into Xymon. In that case you can setup the TITLE definition so that it runs a custom script to determine the graph title. Like this:</p>
<p>	TITLE exec:/usr/local/bin/graphitle</p>
<p>The <b>/usr/local/bin/graphtitle</b> command is then called with the hostname, the graphtype, the period string, and all of the RRD files used as parameters. The script must generate one line of output, which is then used as the title of the graph. Each of the RRD pathname parameters will be enclosed in double quotes.</p>
 <h2>ENVIRONMENT</h2>
<p><b>TEST2RRD</b> Maps service names to graph definitions.</p>
 <h2>NOTES</h2>
<p>Most of the RRD graph definitions shipped with Xymon have been ported from the definitions in the <b>larrd-grapher.cgi</b> CGI from LARRD 0.43c.</p>
 <h2>SEE ALSO</h2>
<p>xymonserver.cfg(5), <a href="/docs/linux/man/1-rrdtool/">rrdtool</a>(1), <a href="/docs/linux/man/1-rrdgraph/">rrdgraph</a>(1)</p>
