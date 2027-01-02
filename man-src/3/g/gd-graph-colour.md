---
title: "GD::Graph::colour(3)"
name: "gd-graph-colour"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gd-graph-colour/"
description: "GD::Graph::colour – Colour manipulation routines for use with GD::Graph"
---

<p>GD::Graph::colour – Colour manipulation routines for use with GD::Graph</p> <h2>SYNOPSIS</h2>
<pre><code>use GD::Graph::colour qw(:colours :lists :files :convert);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>GD::Graph::colour</b> package provides a few routines to work with colours. The functionality of this package is mainly defined by what is needed, now and historically, by the GD::Graph modules.</p> <h2>FUNCTIONS</h2> <h3>colour_list( <i>number of colours</i> )</h3>
<p>Returns a list of <i>number of colours</i> colour names known to the package. Exported with the :lists tag.</p> <h3>sorted_colour_list( <i>number of colours</i> )</h3>
<p>Returns a list of <i>number of colours</i> colour names known to the package, sorted by luminance or hue. <b>NB.</b> Right now it always sorts by luminance. Will add an option in a later stage to decide sorting method at run time. Exported with the :lists tag.</p> <h3>_rgb( <i>colour name</i> )</h3>
<p>Returns a list of the RGB values of <i>colour name</i>. if the colour name is a string of the form that is acceptable to the hex2rgb sub, then the colour will be added to the list dynamically. Exported with the :colours tag.</p> <h3>_hue( <i>R,G,B</i> )</h3>
<p>Returns the hue of the colour with the specified RGB values. Exported with the :colours tag.</p> <h3>_luminance( <i>R,G,B</i> )</h3>
<p>Returns the luminance of the colour with the specified RGB values. Exported with the :colours tag.</p> <h3>add_colour(colourname =&gt; [$r, $g, $b]) or add_colour('#7fe310')</h3>
<p>Self-explanatory. Exported with the :colours tag.</p> <h3>rgb2hex($red, $green, $blue)</h3> <h3>hex2rgb('#7fe310')</h3>
<p>These functions translate a list of RGB values into a hexadecimal string, as is commonly used in HTML and the Image::Magick API, and vice versa. Exported with the :convert tag.</p> <h3>read_rgb( <i>file name</i> )</h3>
<p>Reads in colours from a rgb file as used by the X11 system.</p>
<p>Doing something like:</p>

<pre>    use GD::Graph::bars;
    use GD::Graph::colour;
    GD::Graph::colour::read_rgb(&quot;rgb.txt&quot;) or die &quot;cannot read colours&quot;;
</pre>
<p>Will allow you to use any colours defined in rgb.txt in your graph. Exported with the :files tag.</p> <h2>PREDEFINED COLOUR NAMES</h2>
<p>white, lgray, gray, dgray, black, lblue, blue, dblue, gold, lyellow, yellow, dyellow, lgreen, green, dgreen, lred, red, dred, lpurple, purple, dpurple, lorange, orange, pink, dpink, marine, cyan, lbrown, dbrown.</p> <h2>AUTHOR</h2>
<p>Martien Verbruggen &lt;mgjv@tradingpost.com.au&gt;</p> <h3>Copyright</h3>
<p>GIFgraph: Copyright (c) 1995-1999 Martien Verbruggen. Chart::PNGgraph: Copyright (c) 1999 Steve Bonds. GD::Graph: Copyright (c) 1999 Martien Verbruggen.</p>
<p>All rights reserved. This package is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>GD::Graph, GD::Graph::FAQ</p>
