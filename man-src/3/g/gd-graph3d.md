---
title: "GD::Graph3d(3)"
name: "gd-graph3d"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gd-graph3d/"
description: "GD::Graph3D – Create 3D Graphs with GD and GD::Graph"
---

<p>GD::Graph3D – Create 3D Graphs with GD and GD::Graph</p> <h2>SYNOPSIS</h2>
<pre><code>        use GD::Graph::moduleName;
        my @data = ( 
           ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"],
           [ 1203,  3500,  3973,  2859,  3012,  3423,  1230]
        );
        my $graph = new GD::Graph::moduleName( 400, 300 );
        $graph-&gt;set( 
                x_label           =&gt; 'Day of the week',
                y_label           =&gt; 'Number of hits',
                title             =&gt; 'Daily Summary of Web Site',
        );
        my $gd = $graph-&gt;plot( \@data );</code></pre><p>Where moduleName is one of "bars3d", "lines3d" or "pie3d".</p><h2>DESCRIPTION</h2>
<p>This is the GD::Graph3d extensions module. It provides 3D graphs for the GD::Graph module by Martien Verbruggen, which in turn generates graph using Lincoln Stein's GD.pm.</p>
<p>You use these modules just as you would any of the GD::Graph modules, except that they generate 3d-looking graphs. Each graph type is described below with only the options that are unique to the 3d version. The modules are based on their 2d versions (e.g. GD::Graph::bars3d works like GD::Graph::bars), and support all the options in those. Make sure to read the documentation on GD::Graph.</p>
<dl> 
<dt>GD::Graph::pie3d</dt> 
<dd>This is merely a wrapper around GD::Graph::pie for consistency. It also sets 3d pie mode by default (which GD::Graph does as of version 1.22). All options are exactly as in GD::Graph::pie.</dd> 
<dt>GD::Graph::bars3d</dt> 
<dd>This works like GD::Graph::bars, but draws 3d bars. The following settings are new or changed in GD::Graph::bars3d.</dd>
</dl> <dl> 
<dt>bar_depth</dt> 
<dd>Sets the z-direction depth of the bars. This defaults to 10. If you have a large number of bars or a small chart width, you may want to change this. A visually good value for this is approximately width_of_chart / number_of_bars.</dd> 
<dt>overwrite</dt> 
<dd>In GD::Graph::bars, multiple series of bars are normally drawn side-by-side. You can set overwrite to 1 to tell it to draw each series behind the previous one. By setting overwrite to 2 you can have them drawn on top of each other, that is the series are stacked.</dd> 
<dt>shading</dt> 
<dd>By default this is set to '1' and will shade and highlight the bars (and axes). The light source is at top-left-center which scan well for most computer users. You can disable the shading of bars and axes by specifying a false value for this option.</dd>
</dl> 
<dl> 
<dt>GD::Graph::lines3d</dt> 
<dd>This works like GD::Graph::lines, but draws 3d line. The following settings are new or changed in GD::Graph::line3d.</dd>
</dl> <dl> 
<dt>line_depth</dt> 
<dd>Sets the z-direction depth of the lines. This defaults to 10. If you have a large number of bars or a small chart width, you may want to change this. A visually good value for this is approximately width_of_chart / number_of_bars.</dd> 
<dt>shading</dt> 
<dd>By default this is set to '1' and will shade and highlight the line (and axes). The light source is at top-left-center which scan well for most computer users. You can disable the shading of lines and axes by specifiying a false value for this option.</dd>
</dl>  <h2>VERSION</h2>
<p>0.63 (6 December 2002)</p> <h2>INSTALLATION</h2>
<p>You will need to have the GD::Graph version 1.30 or later installed. You should also have Perl version 5.005 or 5.6 installed.</p>
<p>To install, just do the normal:</p>

<pre>        perl Makefile.PL
        make
        make install
</pre>
<p>The documentation is in GD::Graph::Graph3d.pod.</p> <h2>AUTHOR</h2>
<p>Jeremy Wadsack for Wadsack-Allen Digital Group. &lt;<i>dgsupport at wadsack-allen dot com</i>&gt;</p>
<p>Most of the modules are based on the GD::Graph modules by Martien Verbruggen.</p> <h2>LATEST RELEASE</h2>
<p>The latest release is available from CPAN: http://www.cpan.org/.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1999-2001 Wadsack-Allen. All rights reserved.</p>
<p>Much of the original code is from GD::Graph:</p>
<p>GIFgraph: Copyright (c) 1995-1999 Martien Verbruggen.</p>
<p>Chart::PNGgraph: Copyright (c) 1999 Steve Bonds.</p>
<p>GD::Graph: Copyright (c) 1999 Martien Verbruggen.</p>
<p>This package is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
