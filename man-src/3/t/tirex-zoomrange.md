---
title: "Tirex::Zoomrange(3)"
name: "tirex-zoomrange"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tirex-zoomrange/"
description: "Tirex::Zoomrange – Range of zoom levels"
---

<p>Tirex::Zoomrange – Range of zoom levels</p> <h2>SYNOPSIS</h2>
<pre><code>my $zr = Tirex::Job-&gt;new($name, $min[, $max])</code></pre><h2>DESCRIPTION</h2>
<p>Optionally named zoom level range.</p> <h2>METHODS</h2> <h3>Tirex::Zoomrange-&gt;new('foo', 4, 5)</h3>
<p>Create new range. First argument is the name. Second and third argument the min and max zoom levels. If no max level is given, it is the same as min.</p>
<p>If the name is undef, it is set to 'zMIN-MAX' or 'zMIN' if MIN==MAX.</p> <h3>$zr-&gt;<b>get_name()</b></h3>
<p>Get name.</p> <h3>$zr-&gt;<b>get_min()</b></h3>
<p>Get minimum zoom level in this range.</p> <h3>$zr-&gt;<b>get_max()</b></h3>
<p>Get maximum zoom level in this range.</p> <h3>$zr-&gt;<b>to_s()</b></h3>
<p>Get range as string. Format &quot;MIN-MAX&quot; or &quot;MIN&quot; if MIN==MAX.</p> <h3>$zr-&gt;<b>get_id()</b></h3>
<p>Get id. The id is a simplified version of the name that only contains the characters a-z, 0-9, and _.</p>
