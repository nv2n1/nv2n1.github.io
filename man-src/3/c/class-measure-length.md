---
title: "Class::Measure::Length(3)"
name: "class-measure-length"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-measure-length/"
description: "Class::Measure::Length – Calculate measurements of length."
---

<p>Class::Measure::Length – Calculate measurements of length.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Class::Measure::Length;
    
    print length( 2, 'km' )-&gt;meters();</code></pre><h2>METHODS</h2>
<p>This module inherits all the methods made available by Class::Measure.</p> <h3>length</h3>
<pre>    $m = length( 2, 'metres' );
</pre>
<p>Creates a new measurement object.</p> <h2>UNITS</h2> <h3>International System of Units</h3>
<p>Also known as SI and &quot;metric&quot;, this unit of measure includes the following.</p>

<pre>    kilometre
    metre
    centimetre
    millimetre
    decimetre
    micrometre
    nanometre
</pre>
<p>And all veriations are aliased, such as &quot;m&quot;, &quot;meter&quot;, &quot;meters&quot;, &quot;metres&quot;.</p> <h3>Shared</h3>
<p>These units are shared by with the US and Imperial unit systems.</p>

<pre>    inch
    foot
    yard
    rod
    mile
    chain
    furlong
</pre>
<p>All relevant aliases included.</p> <h3>United Stats</h3>
<p>Units specific to the United States.</p>

<pre>    survey_mile
    link
    fathom
    cable_length
</pre>
<p>Aliases included.</p> <h3>Imperial</h3>
<p>Imperial (english) units. The only unit included in this set is &quot;league&quot;.</p> <h3>Other</h3>
<pre>    light_second
    nautical_mile
</pre> <h2>SUPPORT</h2>
<p>See &quot;SUPPORT&quot; in Class::Measure.</p> <h2>AUTHORS</h2>
<p>See &quot;AUTHORS&quot; in Class::Measure.</p> <h2>LICENSE</h2>
<p>See &quot;LICENSE&quot; in Class::Measure.</p>
