---
title: "calceph_queryposition(1)"
name: "calceph_queryposition"
section: "1"
letter: "c"
url: "/docs/linux/man/1-calceph_queryposition/"
description: "calceph_queryposition – computes the position and velocity of the target from the center using the ephemeris files for a Julian day TDB"
---

<p>calceph_queryposition – computes the position and velocity of the target from the center using the ephemeris files for a Julian day TDB</p> <h2>SYNOPSIS</h2>
<pre><code>calceph_queryposition [juliandate] [target] [center] [file ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>calceph_queryposition</b> displays to the standard output the position and velocity of the target body from the center body for a Julian day TDB using the ephemeris files.</p>
<p>The NAIF identification numbering system is used for the target body and the center body. The position is expressed in kilometers and the velocity is expressed in kilometers per second. These quantities are expressed in the ICRF frame.</p>
 <h2>EXAMPLES</h2>
<dl> 
<dt><b>calceph_queryposition 2450457.0 5 10 examples/example1.bsp</b></dt> 
<dd>Display the position and velocity of the Jupiter barycenter relative to the Sun at the julian date 2450457.0 TDB using the ephemeris file examples/example1.bsp</dd>
</dl> <h2>SEE ALSO</h2>
<p>calceph_queryorientation (1)</p> <h2>BUGS</h2>
<p>No known bugs.</p> <h2>AUTHOR</h2>
<p>Mickael Gastineau (Mickael.Gastineau@obspm.fr)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2008-2024 CNRS, Observatoire de Paris, Observatoire de la Côte d'Azur</p>
