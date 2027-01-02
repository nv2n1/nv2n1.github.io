---
title: "geomutil(3)"
name: "geomutil"
section: "3"
letter: "g"
url: "/docs/linux/man/3-geomutil/"
description: "geomutil – various geometry utilities (introduction)"
---

<p>geomutil - various geometry utilities (introduction)</p> <h2>DESCRIPTION</h2>
<p>The geomutil library contains a collection of miscellaneous geometric utility functions:</p>
<pre>  AnyToPL()   - convert any geom to a polylist
  PLCombine() - combine two polylists into one
  PLConsol()  - consolidate vertices in a polylist
  Bdy()       - generate the boundary (edge) of a geom
</pre>
<p>Each function has its own manual page which gives usage details.</p>
<p>To link your program with the geomutil library you should specify -lgeomutil followed by the usual list of OOGL libraries, as in</p>
<pre>  cc -L${LIBDIR} prog.c -lgeomutil \
    -lstubdraw -lgeom -lvect -lpolylist -lquad \
    -lmesh -lbezier -linst -ltlist -llist -lstub \
    -lgeom -loogl -lbbox -lshade -lcolor -l3d -lm
</pre> <h2>SEE ALSO</h2>
<pre>anytopl(3), plcombine(3), plconsol(3), bdy(3), anytooff(1),
offcombine(1), offconsol(1), bdy(1), geomview(1)</pre> <h2>AUTHOR</h2>
<pre>Celeste Fowler
The Geometry Center</pre>
