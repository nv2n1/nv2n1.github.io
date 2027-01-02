---
title: "CGI::Application::Plugin::DBIProfile::Graph::HTML(3)"
name: "cgi-application-plugin-dbiprofile-graph-html"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-application-plugin-dbiprofile-graph-html/"
description: "CGI::Application::Plugin::DBIProfile::Graph::HTML – VERY basic pure html vertical bar graphing for CAP:DBIProfile."
---

<p>CGI::Application::Plugin::DBIProfile::Graph::HTML – VERY basic pure html vertical bar graphing for CAP:DBIProfile.</p> <h2>SYNOPSIS</h2>
<pre><code>    # in httpd.conf
    SetVar CAP_DBIPROFILE_GRAPHMODULE CGI::Application::Plugin::DBIProfile::Graph::HTML
    PerlSetVar CAP_DBIPROFILE_GRAPHMODULE CGI::Application::Plugin::DBIProfile::Graph::HTML</code></pre><h2>DESCRIPTION</h2>
<p>This module is provided as a basic implementation of graphing for CAP:DBIProfile. It can be used as an example to develop other, more sophisticated, graphing solutions.</p> <h2>GRAPH PLUGIN DEVELOPMENT</h2>
<p>The graphing plugin must have a method called &quot;build_graph&quot;, which must accept options as a hash.</p>
<p>It should return a scalar or scalar ref holding the HTML output needed to generate your graph.</p>
<p>The following options will be passed to the &quot;build_graph&quot; method:</p>
<dl> 
<dt>self</dt> 
<dd>The cgiapp object.</dd> 
<dt>mode_param</dt> 
<dd>$self-&gt;mode_param - the runmode variable used to determine runmode (useful for creating links back to ourselves).</dd> 
<dt>title</dt> 
<dd>A textual title for your graph. You don't have to use this, but is there if you want it.</dd> 
<dt>ylabel</dt> 
<dd>Label for values we're graphing. Either &quot;Count&quot; or &quot;Seconds&quot;.</dd> 
<dt>data</dt> 
<dd>An array of the datapoints to graph.</dd> 
<dt>tags</dt> 
<dd>Labels for each datapoint which match the labels that will be used on the sql statement list (1 to however many items there are).</dd>
</dl>
<p>The easiest graphs to implement are fully inline - ie. it doesn't need to make any external calls (no &lt;image&gt; or &lt;embed&gt; tags and such). CGI::Application::Plugin::DBIProfile::Graph::HTML is an example of this. Other possible candidates are Plotr and Open Flash Chart (using js interface to populate data).</p>
<p>Another inline solution is to use the &lt;img src=&quot;data:uri&quot;&gt; scheme. An example of this can be found in CGI::Application::Plugin::DBIProfile::Graph::GDGraphInline. Please note, this isn't supported under MSIE.</p>
<p>In order to generate a graph that isn't inline, you'll need to pass the data to be graphed with your call to the external object. For example, if you want to use GDGraph, you could create a separate cgi script that returns graphs based on params passed to it, and return an approapriate image tag to from your graphing module. For example:</p>

<pre>    &lt;img src=&quot;/cgi-bin/graph.pl?data=20,14,42&amp;tags=1,2,3&quot;&gt;
</pre>
<p>Another way, would be to add a runmode in a CGI::Application &quot;init&quot; hook, and pass that runmode in a link back to the same script, and include your graph module in our script with a use statement. An example of this can be found in CGI::Application::Plugin::DBIProfile::Graph::SVGTT.</p> <h2>REQUIREMENTS</h2>
<pre>    L&lt;HTML::Template&gt;
</pre> <h2>SEE ALSO</h2>
<pre>    L&lt;CGI::Application::Plugin::DBIProfile&gt;
    L&lt;CGI::Application::Plugin::DBIProfile::Graph::GDGraphInline&gt;
    L&lt;CGI::Application::Plugin::DBIProfile::Graph::SVGTT&gt;
</pre> <h2>AUTHOR</h2>
<pre>    Joshua I Miller, L&lt;unrtst@cpan.org&gt;
</pre> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2007 Joshua Miller, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
