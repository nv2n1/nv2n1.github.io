---
title: "Template::Plugin::GD::Graph::mixed(3)"
name: "template-plugin-gd-graph-mixed"
section: "3"
letter: "t"
url: "/docs/linux/man/3-template-plugin-gd-graph-mixed/"
description: "Template::Plugin::GD::Graph::mixed – Create mixed graphs with axes and legends"
---

<p>Template::Plugin::GD::Graph::mixed – Create mixed graphs with axes and legends</p> <h2>SYNOPSIS</h2>
<pre><code>    [% USE g = GD.Graph.mixed(x_size, y_size); %]</code></pre><h2>EXAMPLES</h2>
<pre>    [% FILTER null;
        data = [
            [&quot;1st&quot;,&quot;2nd&quot;,&quot;3rd&quot;,&quot;4th&quot;,&quot;5th&quot;,&quot;6th&quot;,&quot;7th&quot;, &quot;8th&quot;, &quot;9th&quot;],
            [    1,    2,    5,    6,    3,  1.5,   -1,    -3,    -4],
            [   -4,   -3,    1,    1,   -3, -1.5,   -2,    -1,     0],
            [    9,    8,    9,  8.4,  7.1,  7.5,    8,     3,    -3],
            [  0.1,  0.2,  0.5,  0.4,  0.3,  0.5,  0.1,     0,   0.4],
            [ -0.1,    2,    5,    4,   -3,  2.5,  3.2,     4,    -4],
        ];  
            
        USE my_graph = GD.Graph.mixed();
        
        my_graph.set(
            types =&gt; ['lines', 'lines', 'points', 'area', 'linespoints'],
            default_type =&gt; 'points',
        );  
        
        my_graph.set(
       
            x_label         =&gt; 'X Label',
            y_label         =&gt; 'Y label',
            title           =&gt; 'A Mixed Type Graph',
            y_max_value     =&gt; 10, 
            y_min_value     =&gt; -5,
            y_tick_number   =&gt; 3,
            y_label_skip    =&gt; 0,
            x_plot_values   =&gt; 0,
            y_plot_values   =&gt; 0,
                
            long_ticks      =&gt; 1, 
            x_ticks         =&gt; 0,  
                
            legend_marker_width =&gt; 24,
            line_width      =&gt; 3,
            marker_size     =&gt; 5,
            bar_spacing     =&gt; 8,
            transparent     =&gt; 0,
        );
         
        my_graph.set_legend('one', 'two', 'three', 'four', 'five', 'six');
        my_graph.plot(data).png | stdout(1);
       END;
    -%]
</pre> <h2>DESCRIPTION</h2>
<p>The GD.Graph.mixed plugin provides an interface to the GD::Graph::mixed class defined by the GD::Graph module. It allows one or more (x,y) data sets to be plotted with various styles (lines, points, bars, areas etc).</p>
<p>See GD::Graph for more details.</p> <h2>AUTHOR</h2>
<p>Thomas Boutell wrote the GD graphics library.</p>
<p>Lincoln D. Stein wrote the Perl GD modules that interface to it.</p>
<p>Martien Verbruggen wrote the GD::Graph module.</p>
<p>Craig Barratt &lt;craig@arraycomm.com&gt; wrote the original GD plugins for the Template Toolkit (2001).</p>
<p>Andy Wardley &lt;abw@cpan.org&gt; extracted them from the TT core into a separate distribution for TT version 2.15.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Craig Barratt &lt;craig@arraycomm.com&gt;, 2006 Andy Wardley &lt;abw@cpan.org&gt;.</p>
<p>GD::Graph is copyright 1999 Martien Verbruggen.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Template::Plugin::GD, Template::Plugin::GD::Graph::lines, Template::Plugin::GD::Graph::lines3d, Template::Plugin::GD::Graph::bars, Template::Plugin::GD::Graph::bars3d, Template::Plugin::GD::Graph::points, Template::Plugin::GD::Graph::linespoints, Template::Plugin::GD::Graph::area, Template::Plugin::GD::Graph::pie, Template::Plugin::GD::Graph::pie3d, GD</p>
