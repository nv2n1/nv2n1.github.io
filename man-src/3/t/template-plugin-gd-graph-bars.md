---
title: "Template::Plugin::GD::Graph::bars(3)"
name: "template-plugin-gd-graph-bars"
section: "3"
letter: "t"
url: "/docs/linux/man/3-template-plugin-gd-graph-bars/"
description: "Template::Plugin::GD::Graph::bars – Create bar graphs with axes and legends"
---

<p>Template::Plugin::GD::Graph::bars – Create bar graphs with axes and legends</p> <h2>SYNOPSIS</h2>
<pre><code>    [% USE g = GD.Graph.bars(x_size, y_size); %]</code></pre><h2>EXAMPLES</h2>
<pre>    [% FILTER null;
        data = [  
            [&quot;1st&quot;,&quot;2nd&quot;,&quot;3rd&quot;,&quot;4th&quot;,&quot;5th&quot;,&quot;6th&quot;,&quot;7th&quot;, &quot;8th&quot;, &quot;9th&quot;],
            [    1,    2,    5,    6,    3,  1.5,    1,     3,     4],
        ];
        
        USE my_graph = GD.Graph.bars();
        
        my_graph.set(
            x_label         =&gt; 'X Label',
            y_label         =&gt; 'Y label',
            title           =&gt; 'A Simple Bar Chart',
            y_max_value     =&gt; 8,
            y_tick_number   =&gt; 8, 
            y_label_skip    =&gt; 2,
            # shadows
            bar_spacing     =&gt; 8,
            shadow_depth    =&gt; 4, 
            shadowclr       =&gt; 'dred',
            transparent     =&gt; 0,
        );      
        my_graph.plot(data).png | stdout(1);
       END;
    -%]
    [% FILTER null;
        data = [
            [&quot;1st&quot;,&quot;2nd&quot;,&quot;3rd&quot;,&quot;4th&quot;,&quot;5th&quot;,&quot;6th&quot;,&quot;7th&quot;, &quot;8th&quot;, &quot;9th&quot;],
            [    5,   12,   24,   33,   19,    8,    6,    15,    21],
            [    1,    2,    5,    6,    3,  1.5,    1,     3,     4],
        ];      
        
        USE my_graph = GD.Graph.bars();
        my_graph.set(
            x_label         =&gt; 'X Label',
            y_label         =&gt; 'Y label',
            title           =&gt; 'Two data sets',
        
            # shadows
            bar_spacing     =&gt; 8,
            shadow_depth    =&gt; 4,
            shadowclr       =&gt; 'dred',
            long_ticks      =&gt; 1,
            y_max_value     =&gt; 40,
            y_tick_number   =&gt; 8,
            y_label_skip    =&gt; 2,
            bar_spacing     =&gt; 3,
            accent_treshold =&gt; 200,
            transparent     =&gt; 0,
        );
        my_graph.set_legend( 'Data set 1', 'Data set 2' );
        my_graph.plot(data).png | stdout(1);
       END;
    -%]
</pre> <h2>DESCRIPTION</h2>
<p>The GD.Graph.bars plugin provides an interface to the GD::Graph::bars class defined by the GD::Graph module. It allows one or more (x,y) data sets to be plotted with each point represented by a bar, in addition to axes and legends.</p>
<p>See GD::Graph for more details.</p> <h2>AUTHOR</h2>
<p>Thomas Boutell wrote the GD graphics library.</p>
<p>Lincoln D. Stein wrote the Perl GD modules that interface to it.</p>
<p>Martien Verbruggen wrote the GD::Graph module.</p>
<p>Craig Barratt &lt;craig@arraycomm.com&gt; wrote the original GD plugins for the Template Toolkit (2001).</p>
<p>Andy Wardley &lt;abw@cpan.org&gt; extracted them from the TT core into a separate distribution for TT version 2.15.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Craig Barratt &lt;craig@arraycomm.com&gt;, 2006 Andy Wardley &lt;abw@cpan.org&gt;.</p>
<p>GD::Graph is copyright 1999 Martien Verbruggen.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Template::Plugin::GD, Template::Plugin::GD::Graph::lines, Template::Plugin::GD::Graph::lines3d, Template::Plugin::GD::Graph::bars3d, Template::Plugin::GD::Graph::points, Template::Plugin::GD::Graph::linespoints, Template::Plugin::GD::Graph::area, Template::Plugin::GD::Graph::mixed, Template::Plugin::GD::Graph::pie, Template::Plugin::GD::Graph::pie3d, GD</p>
