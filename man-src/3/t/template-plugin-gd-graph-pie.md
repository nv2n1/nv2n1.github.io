---
title: "Template::Plugin::GD::Graph::pie(3)"
name: "template-plugin-gd-graph-pie"
section: "3"
letter: "t"
url: "/docs/linux/man/3-template-plugin-gd-graph-pie/"
description: "Template::Plugin::GD::Graph::pie – Create pie charts with legends"
---

<p>Template::Plugin::GD::Graph::pie – Create pie charts with legends</p> <h2>SYNOPSIS</h2>
<pre><code>    [% USE g = GD.Graph.pie(x_size, y_size); %]</code></pre><h2>EXAMPLES</h2>
<pre>    [% FILTER null;
        data = [
            [&quot;1st&quot;,&quot;2nd&quot;,&quot;3rd&quot;,&quot;4th&quot;,&quot;5th&quot;,&quot;6th&quot;],
            [    4,    2,    3,    4,    3,  3.5]
        ];
        USE my_graph = GD.Graph.pie( 250, 200 );
        my_graph.set(
                title =&gt; 'A Pie Chart',
                label =&gt; 'Label',
                axislabelclr =&gt; 'black',
                pie_height =&gt; 36,
                transparent =&gt; 0,
        );
        my_graph.plot(data).png | stdout(1);
       END;
    -%]
</pre> <h2>DESCRIPTION</h2>
<p>The GD.Graph.pie plugin provides an interface to the GD::Graph::pie class defined by the GD::Graph module. It allows an (x,y) data set to be plotted as a pie chart. The x values are typically strings.</p>
<p>See GD::Graph for more details.</p> <h2>AUTHOR</h2>
<p>Thomas Boutell wrote the GD graphics library.</p>
<p>Lincoln D. Stein wrote the Perl GD modules that interface to it.</p>
<p>Martien Verbruggen wrote the GD::Graph module.</p>
<p>Craig Barratt &lt;craig@arraycomm.com&gt; wrote the original GD plugins for the Template Toolkit (2001).</p>
<p>Andy Wardley &lt;abw@cpan.org&gt; extracted them from the TT core into a separate distribution for TT version 2.15.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Craig Barratt &lt;craig@arraycomm.com&gt;, 2006 Andy Wardley &lt;abw@cpan.org&gt;.</p>
<p>GD::Graph is copyright 1999 Martien Verbruggen.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Template::Plugin::GD, Template::Plugin::GD::Graph::lines, Template::Plugin::GD::Graph::lines3d, Template::Plugin::GD::Graph::bars, Template::Plugin::GD::Graph::bars3d, Template::Plugin::GD::Graph::points, Template::Plugin::GD::Graph::linespoints, Template::Plugin::GD::Graph::area, Template::Plugin::GD::Graph::mixed, Template::Plugin::GD::Graph::pie3d, GD</p>
