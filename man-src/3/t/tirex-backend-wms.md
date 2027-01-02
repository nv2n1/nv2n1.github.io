---
title: "Tirex::Backend::WMS(3)"
name: "tirex-backend-wms"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tirex-backend-wms/"
description: "Tirex::Backend::WMS – WMS backend for Tirex"
---

<p>Tirex::Backend::WMS – WMS backend for Tirex</p> <h2>DESCRIPTION</h2>
<p>Simple &quot;renderer&quot; that gets the map image from a WMS server. The WMS server must support the right SRS (EPSG:3857 or the informal EPSG:900913).</p>
<p>Only WMS 1.1.1 is currently supported.</p>
<p>Config parameters for the map file:</p>
<dl> 
<dt>url url prefix</dt> 
 
<dt>layers list of comma-separated layers</dt> 
 
<dt>srs spatial reference system, 'EPSG:3857' etc.</dt> 
 
<dt>transparent TRUE or FALSE</dt> 

</dl> <h2>METHODS</h2> <h3>$backend-&gt;<b>init()</b></h3>
<p>This method initializes things specific to this backend.</p> <h3>$backend-&gt;<b>create_metatile()</b></h3>
<p>Create a metatile.</p>
