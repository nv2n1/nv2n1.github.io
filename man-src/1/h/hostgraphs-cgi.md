---
title: "hostgraphs.cgi(1)"
name: "hostgraphs-cgi"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hostgraphs-cgi/"
description: "hostgraphs.cgi – CGI program to show multiple graphs"
---

<p>hostgraphs.cgi – CGI program to show multiple graphs</p> <h2>SYNOPSIS</h2>
<pre><code>hostgraph.cgi</code></pre><h2>DESCRIPTION</h2>
<p><b>hostgraph.cgi</b> is invoked as a CGI script via the hostgraph.sh CGI wrapper.</p>
<p>If no parameters are provided when invoked, it will present a form where the user can select a time period, one or more hosts, and a set of graphs.</p>
<p>The parameters selected by the user are passed to a second invocation of hostgraph.cgi, and result in a webpage showing a list of graph images based on the trend data stored about the hosts.</p>
<p>If multiple graph-types are selected, hostgraph.cgi will display a list of graphs, with one graph per type.</p>
<p>If multiple hosts are selected, hostgraph.cgi will attempt to display a multi-host graph for each type where the graphs for all hosts are overlayed in a single image, allowing for easy comparison of the hosts.</p>
<p>The hostlist uses the PAGEPATH cookie provided by Xymon webpages to select the list of hosts to present. Only the hosts visible on the page where hostgraph.cgi is invoked from will be visible.</p>
<p>The resulting graph page can be bookmarked, but the bookmark also fixates the time period shown.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>--env=FILENAME</dt> 
<dd>Loads the environment defined in FILENAME before executing the CGI script.  </dd>
</dl> <h2>BUGS</h2>
<p>This utility is experimental. It may change in a future release of Xymon.</p>
<p>It is possible for the user to select graphs which do not exist. This results in broken image links.</p>
<p>The set of graph-types is fixed in the server/web/hostgraphs_form template and does not adjust to which graphs are available.</p>
<p>If the tool is invoked directly, all hosts defined in Xymon will be listed.</p>
 <h2>SEE ALSO</h2>
<p>hosts.cfg(5), xymonserver.cfg(5)</p>
