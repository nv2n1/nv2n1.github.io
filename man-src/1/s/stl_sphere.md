---
title: "stl_sphere(1)"
name: "stl_sphere"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stl_sphere/"
description: "stl_sphere – stl_sphere outputs an STL file of a single sphere."
---

<p>stl_sphere – stl_sphere outputs an STL file of a single sphere.</p> <h2>DESCRIPTION</h2>
<p>stl_sphere outputs an STL file of a single sphere.</p>
<p>usage: stl_sphere [-r &lt;radius&gt;] [-s &lt;longitudinal segments&gt;] [-t &lt;latitudinal segments&gt;] [ &lt;output file&gt; ]</p>
<dl> 
<dt>Outputs an stl file of a sphere with the provided radius and number of segments.</dt> 
<dd>If the radius is omitted, it defaults to 1. If longitudinal segments is omitted, it defaults to 32. If latitudinal segments is omitted, it defaults to half the longitudinal segments. If no output file is provided, data is sent to stdout.</dd>
</dl>
