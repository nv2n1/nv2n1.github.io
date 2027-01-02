---
title: "PDL::Graphics::TriD::Contours(3)"
name: "pdl-graphics-trid-contours"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdl-graphics-trid-contours/"
description: "PDL::Graphics::TriD::Contours – 3D Surface contours for TriD"
---

<p>PDL::Graphics::TriD::Contours – 3D Surface contours for TriD</p> <h2>SYNOPSIS</h2>
<pre><code>    # A simple contour plot in black and white
    use PDL::Graphics::TriD;
    use PDL::Graphics::TriD::Contours;
    $size = 25;
    $x = (xvals zeroes $size,$size) / $size;
    $y = (yvals zeroes $size,$size) / $size;
    $z = (sin($x*6.3) * sin($y*6.3)) ** 3;
    $data=PDL::Graphics::TriD::Contours-&gt;new($z,
               [$z-&gt;xvals/$size,$z-&gt;yvals/$size,0]);
    PDL::Graphics::TriD::graph_object($data)</code></pre><h2>FUNCTIONS</h2> <h3><b>new()</b></h3>
<p>Define a new contour plot for TriD.</p>

<pre>  $data=PDL::Graphics::TriD::Contours-&gt;new($d,[$x,$y,$z],[$r,$g,$b],$options);
</pre>
<p>where $d is a 2D pdl of data to be contoured. [$x,$y,$z] define a 3D map of $d into the visualization space [$r,$g,$b] is an optional [3,1] ndarray specifying the contour color and $options is a hash reference to a list of options documented below. Contours can also be coloured by value using the set_color_table function.</p>

<pre>  ContourInt  =&gt; 0.7  # explicitly set a contour interval
  ContourMin  =&gt; 0.0  # explicitly set a contour minimum
  ContourMax  =&gt; 10.0 # explicitly set a contour maximum
  ContourVals =&gt; $pdl # explicitly set all contour values
  Label =&gt; [1,5,$myfont] # see addlabels below
  If ContourVals is specified ContourInt, ContourMin, and ContourMax
  are ignored.  If no options are specified, the algorithm tries to
  choose values based on the data supplied.
</pre> <h3><b>addlabels()</b></h3>
<p>Add labels to a contour plot</p>

<pre>  $contour-&gt;addlabels($labelint,$segint);
</pre>
<p>$labelint is the integer interval between labeled contours. If you have 8 contour levels and specify $labelint=3 addlabels will attempt to label the 1st, 4th, and 7th contours. $labelint defaults to 1.</p>
<p>$segint specifies the density of labels on a single contour level. Each contour level consists of a number of connected line segments, $segint defines how many of these segments get labels. $segint defaults to 5, that is every fifth line segment will be labeled.</p> <h3>set_colortable($table)</h3>
<p>Sets contour level colors based on the color table.</p>
<p>$table is passed in as either an ndarray of [3,n] colors, where n is the number of contour levels, or as a reference to a function which expects the number of contour levels as an argument and returns a [3,n] ndarray. It should be straight forward to use the PDL::Graphics::LUT tables in a function which subsets the 256 colors supplied by the look up table into the number of colors needed by Contours.</p> <h3><b>coldhot_colortable()</b></h3>
<p>A simple colortable function for use with the set_colortable function.</p>
<p>coldhot_colortable defines a blue red spectrum of colors where the smallest contour value is blue, the highest is red and the others are shades in between.</p>
