---
title: "CGI::Application::Plugin::DBIProfile::Graph::HTMLBarGraph(3)"
name: "cgi-application-plugin-dbiprofile-graph-htmlbargraph"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-application-plugin-dbiprofile-graph-htmlbargraph/"
description: "CGI::Application::Plugin::DBIProfile::Graph::HTMLBarGraph – If it weren't for HTML::BarGraph bugs, this would work."
---

<p>CGI::Application::Plugin::DBIProfile::Graph::HTMLBarGraph – If it weren't for HTML::BarGraph bugs, this would work.</p> <h2>DO NOT USE THIS</h2>
<p>This is provided because I had it done, and it provides another example, but there are bugs in HTML::BarGraph.</p>
<p>If HTML::BarGraph ever gets fixed, this will start to work correctly. The problem is its use of globals to track things like $maxval, which throws off scaling of the graph for subsequent calls to <b>graph()</b>.</p> <h2>BUGS</h2>
<p>HTML::BarGraph is not mod_perl safe. It has globals that track, for instance, $maxval. That doesn't get reset accross calls to <b>graph()</b>, so whatever your largest value graphed is, that will set the scale of all graphs to come. Actually, it's not even single process safe... you can't make more than one call to <b>graph()</b>.</p> <h2>SEE ALSO</h2>
<pre>    L&lt;CGI::Application::Plugin::DBIProfile&gt;
</pre> <h2>AUTHOR</h2>
<pre>    Joshua I Miller, L&lt;unrtst@cpan.org&gt;
</pre> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2007 Joshua Miller, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
