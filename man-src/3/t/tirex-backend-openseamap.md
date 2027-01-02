---
title: "Tirex::Backend::OpenSeaMap(3)"
name: "tirex-backend-openseamap"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tirex-backend-openseamap/"
description: "Tirex::Backend::OpenSeaMap – OpenSeaMap backend for Tirex"
---

<p>Tirex::Backend::OpenSeaMap – OpenSeaMap backend for Tirex</p> <h2>DESCRIPTION</h2>
<p>This backend calls an external Java program to generate an OpenSeaMap meta tile. The Java program is here: https://svn.openstreetmap.org/applications/editors/josm/plugins/seachart/jrenderpgsql/</p>
<p>Config parameters for the map file:</p>
<dl> 
<dt>dburl the JDBC database connection URL, with username and password if needed</dt> 
 
<dt>jar the JAR file containing the JRenderPsql class to use</dt> 
 
<dt>scalefactor the scale factor (defaults to 1.0)</dt> 
 
<dt>tilesize the tile size (should be 256 * scalefactor to avoid issues)</dt> 

</dl> <h2>METHODS</h2> <h3>$backend-&gt;<b>init()</b></h3>
<p>This method initializes things specific to this backend.</p> <h3>$backend-&gt;check_map_config($map)</h3> <h3>$backend-&gt;<b>create_metatile()</b></h3>
<p>Create a metatile.</p>
