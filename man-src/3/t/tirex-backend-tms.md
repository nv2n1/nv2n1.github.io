---
title: "Tirex::Backend::TMS(3)"
name: "tirex-backend-tms"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tirex-backend-tms/"
description: "Tirex::Backend::TMS – TMS backend for Tirex"
---

<p>Tirex::Backend::TMS – TMS backend for Tirex</p> <h2>DESCRIPTION</h2>
<p>Simple &quot;renderer&quot; that gets the map image from a TMS server. The TMS server is assumed to be a standard EPSG:3857 service with standard tiling scheme.</p>
<p>Config parameters for the map file:</p>
<dl> 
<dt>url url template (should contain {x}, {y}, {z} which are replaced) =item slots maximum number of parallel connections per backend process</dt> 

</dl> <h2>METHODS</h2> <h3>$backend-&gt;<b>init()</b></h3>
<p>This method initializes things specific to this backend.</p> <h3>$backend-&gt;<b>create_metatile()</b></h3>
<p>Create a metatile.</p>
