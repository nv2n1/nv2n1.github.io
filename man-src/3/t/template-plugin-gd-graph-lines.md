---
title: "Template::Plugin::GD::Graph::lines(3)"
name: "template-plugin-gd-graph-lines"
section: "3"
letter: "t"
url: "/docs/linux/man/3-template-plugin-gd-graph-lines/"
description: "Template::Plugin::GD::Graph::lines – Create line graphs with axes and legends"
---

<p>Template::Plugin::GD::Graph::lines – Create line graphs with axes and legends</p> <h2>SYNOPSIS</h2>
<pre><code>    [% USE g = GD.Graph.lines(x_size, y_size); %]</code></pre><h2>EXAMPLES</h2>
<pre>    [% FILTER null;
        USE g = GD.Graph.lines(300,200);
        x = [1, 2, 3, 4];
        y = [5, 4, 2, 3];
        g.set(
                x_label =&gt; 'X Label',
                y_label =&gt; 'Y label',
                title =&gt; 'Title'
        );
        g.plot([x, y]).png | stdout(1);
       END;
    -%]
    [% FILTER null;
        data = [
            [&quot;Jan&quot;, &quot;Feb&quot;, &quot;Mar&quot;, &quot;Apr&quot;, &quot;May&quot;, &quot;Jun&quot;, &quot;Jul&quot;, &quot;Aug&quot;,
                                         &quot;Sep&quot;, &quot;Oct&quot;, &quot;Nov&quot;, &quot;Dec&quot;, ],
            [-5, -4, -3, -3, -1,  0,  2,  1,  3,  4,  6,  7],
            [4,   3,  5,  6,  3,1.5, -1, -3, -4, -6, -7, -8],
            [1,   2,  2,  3,  4,  3,  1, -1,  0,  2,  3,  2],
        ];
        
        USE my_graph = GD.Graph.lines();
        my_graph.set(
                x_label =&gt; 'Month',
                y_label =&gt; 'Measure of success',
                title =&gt; 'A Simple Line Graph',
                y_max_value =&gt; 8,
                y_min_value =&gt; -8,
                y_tick_number =&gt; 16,
                y_label_skip =&gt; 2,
                box_axis =&gt; 0,
                line_width =&gt; 3,
                zero_axis_only =&gt; 1,
                x_label_position =&gt; 1,
                y_label_position =&gt; 1,
                x_label_skip =&gt; 3,
                x_tick_offset =&gt; 2,
                transparent =&gt; 0,
        );
        my_graph.set_legend(&quot;Us&quot;, &quot;Them&quot;, &quot;Others&quot;);
        my_graph.plot(data).png | stdout(1);
       END;
    -%]
</pre> <h2>DESCRIPTION</h2>
<p>The GD.Graph.lines plugin provides an interface to the GD::Graph::lines class defined by the GD::Graph module. It allows one or more (x,y) data sets to be plotted as y versus x lines with axes and legends.</p>
<p>See GD::Graph for more details.</p> <h2>AUTHOR</h2>
<p>Thomas Boutell wrote the GD graphics library.</p>
<p>Lincoln D. Stein wrote the Perl GD modules that interface to it.</p>
<p>Martien Verbruggen wrote the GD::Graph module.</p>
<p>Craig Barratt &lt;craig@arraycomm.com&gt; wrote the original GD plugins for the Template Toolkit (2001).</p>
<p>Andy Wardley &lt;abw@cpan.org&gt; extracted them from the TT core into a separate distribution for TT version 2.15.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Craig Barratt &lt;craig@arraycomm.com&gt;, 2006 Andy Wardley &lt;abw@cpan.org&gt;.</p>
<p>GD::Graph is copyright 1999 Martien Verbruggen.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Template::Plugin::GD, Template::Plugin::GD::Graph::lines3d, Template::Plugin::GD::Graph::bars, Template::Plugin::GD::Graph::bars3d, Template::Plugin::GD::Graph::points, Template::Plugin::GD::Graph::linespoints, Template::Plugin::GD::Graph::area, Template::Plugin::GD::Graph::mixed, Template::Plugin::GD::Graph::pie, Template::Plugin::GD::Graph::pie3d, GD</p>
