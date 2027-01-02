---
title: "Tirex::Metatiles::Range(3)"
name: "tirex-metatiles-range"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tirex-metatiles-range/"
description: "Tirex::Metatiles::Range – range of metatiles"
---

<p>Tirex::Metatiles::Range – range of metatiles</p> <h2>SYNOPSIS</h2>
<pre><code> use Tirex::Metatiles::Range;
 $range = Tirex::Metatiles::Range-&gt;new( z =&gt; '3-4', lon =&gt; '8-9', lat =&gt; '48-49' );</code></pre><h2>DESCRIPTION</h2>
<p>A range of metatiles for one or more maps, one or more zoom levels and an x/y range for a lon/lat bounding box.</p>
<p>Is used to easily iterate over all those metatiles.</p> <h2>METHODS</h2> <h3>Tirex::Metatiles::Range-&gt;new(...)</h3>
<p>Create new range.</p> <h3>$range-&gt;<b>reset()</b></h3>
<p>Reset range, so that the next call to <b>next()</b> will return the first metatile in the range.</p>
<p>Returns range itself.</p> <h3>$range-&gt;<b>count()</b></h3>
<p>Calculates how many metatiles there are in this range.</p> <h3>$range-&gt;<b>get_metatiles()</b></h3>
<p>Return the number of metatiles you already got out of this range with <b>next()</b>.</p> <h3>$range-&gt;<b>to_s()</b></h3>
<p>Return string describing the range.</p> <h3>$range-&gt;<b>next()</b></h3>
<p>Get next metatile from the range.</p>
<p>Returns undef if there are no more metatiles.</p>
