---
title: "showgraph.cgi(1)"
name: "showgraph-cgi"
section: "1"
letter: "s"
url: "/docs/linux/man/1-showgraph-cgi/"
description: "showgraph.cgi – CGI to generate Xymon trend graphs"
---

<p>showgraph.cgi – CGI to generate Xymon trend graphs</p> <h2>SYNOPSIS</h2>
<pre><code>showgraph [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>showgraph.cgi</b> is invoked as a CGI script via the showgraph.sh CGI wrapper.</p>
<p>showgraph.cgi is passed a QUERY_STRING environment variable with the following parameters:</p>
<p><b>host</b> Name of the host to generate a graph for</p>
<p><b>service</b> Name of the service to generate a graph for</p>
<p><b>disp</b> Display-name of the host, used on the generated graphs instead of hostname.</p>
<p><b>graph</b> Can be &quot;hourly&quot;, &quot;daily&quot;, &quot;weekly&quot; or &quot;monthly&quot; to select the time period that the graph covers.</p>
<p><b>first</b> Used to split multi-graphs into multiple graphs. This causes showgraph.cgi to generate only the graphs starting with the &quot;first'th&quot; graph and continuing for &quot;count&quot;.</p>
<p><b>count</b> Number of graphs in a multi-graph.</p>
<p><b>upper</b> Set the upper limit of the graph. See <i><a href="/docs/linux/man/1-rrdgraph/">rrdgraph</a>(1)</i> for a description of the &quot;-u&quot; option.</p>
<p><b>lower</b> Set the lower limit of the graph. See <i><a href="/docs/linux/man/1-rrdgraph/">rrdgraph</a>(1)</i> for a description of the &quot;-l&quot; option.</p>
<p><b>graph_start</b> Set the starttime of the graph. This is used in zoom-mode.</p>
<p><b>graph_end</b> Set the end-time of the graph. This is used in zoom-mode.</p>
<p><b>action=menu</b> Generate an HTML page with links to 4 graphs, representing the hourly, weekly, monthly and yearly graphs. Doesn't actually generate any graphs, only the HTML that links to the graphs.</p>
<p><b>action=selzoom</b> Generate an HTML page with link to single graph, and with JavaScript code that lets the user select part of the graph for a zoom-operation. The JavaScript invokes showgraph.cgi with &quot;action=showzoom&quot; to generate the zoomed graph webpage.</p>
<p><b>action=showzoom</b> Generate HTML with a link to the zoomed graph image. This link goes to an &quot;action=view&quot; invocation of showgraph.cgi.</p>
<p><b>action=view</b> Generate a single graph image.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>--config=FILENAME</dt> 
<dd>Loads the graph configuration file from FILENAME. If not specified, the file $XYMONHOME/etc/graphs.cfg is used. See the <i>graphs.cfg(5)</i> for details about this file.  </dd> 
<dt>--env=FILENAME</dt> 
<dd>Loads the environment settings defined in FILENAME before executing the CGI.  </dd> 
<dt>--rrddir=DIRECTORY</dt> 
<dd>The top-level directory for the RRD files. If not specified, the directory given by the XYMONRRDS environment is used.  </dd> 
<dt>--save=FILENAME</dt> 
<dd>Instead of returning the image via the CGI interface (i.e. on stdout), save the generated image to FILENAME.  </dd> 
<dt>--debug</dt> 
<dd>Enable debugging output.  </dd>
</dl> <h2>ENVIRONMENT</h2>
<p><b>QUERY_STRING</b> Provided by the webserver CGI interface, this decides what graph to generate.</p>
<p><b>RRDGRAPHOPTS</b> RRD-specific options for the graph. This is usually set in the <i>xymonserver.cfg(5)</i> file.</p>
 <h2>FILES</h2>
<p><b>graphs.cfg:</b> The configuration file determining how graphs are generated from RRD files.</p>
 <h2>SEE ALSO</h2>
<p>graphs.cfg(5), xymon(7), <a href="/docs/linux/man/1-rrdtool/">rrdtool</a>(1)</p>
