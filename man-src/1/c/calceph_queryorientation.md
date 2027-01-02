---
title: "calceph_queryorientation(1)"
name: "calceph_queryorientation"
section: "1"
letter: "c"
url: "/docs/linux/man/1-calceph_queryorientation/"
description: "calceph_queryorientation – computes the orientation of the target body using the ephemeris files for a Julian day TDB"
---

<p>calceph_queryorientation – computes the orientation of the target body using the ephemeris files for a Julian day TDB</p> <h2>SYNOPSIS</h2>
<pre><code>calceph_queryorientation [juliandate] [target] [file ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>calceph_queryorientation</b> displays to the standard output the euler angles of the orientation of the target body for a Julian day TDB using the ephemeris files.</p>
<p>The NAIF identification numbering system is used for the target body. The euler angles are expressed in radians. These quantities are expressed in the ICRF frame.</p>

 <h2>EXAMPLES</h2>
<dl> 
<dt><b>calceph_queryorientation 244357.5 1900301 examples/example1.bpc</b></dt> 
<dd>Display the orientation of the Moon at the julian date 244357.5 TDB using the ephemeris file examples/example1.bpc</dd>
</dl> <h2>SEE ALSO</h2>
<p>calceph_queryposition (1)</p> <h2>BUGS</h2>
<p>No known bugs.</p> <h2>AUTHOR</h2>
<p>Mickael Gastineau (Mickael.Gastineau@obspm.fr)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2008-2024 CNRS, Observatoire de Paris, Observatoire de la Côte d'Azur</p>
