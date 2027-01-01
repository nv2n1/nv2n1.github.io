---
title: "t.vect.observe.strds(1)"
name: "t-vect-observe-strds"
section: "1"
letter: "t"
url: "/docs/linux/man/1-t-vect-observe-strds/"
description: "t.vect.observe.strds – Observes specific locations in a space time raster dataset over a period of time using vector points."
---

<p><i></i><b>t.vect.observe.strds</b> - Observes specific locations in a space time raster dataset over a period of time using vector points.</p> <h2>KEYWORDS</h2>
<p>temporal, sampling, vector, time</p> <h2>SYNOPSIS</h2>
<p>t.vect.observe.strds t.vect.observe.strds --help t.vect.observe.strds input=name strds=name[,name,...] output=name vector_output=name columns=string[,string,...] [where=sql_query] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>--overwrite</b></dt> 
<dd>Allow output files to overwrite existing files</dd> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>input</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of input vector map <br/> Or data source for direct OGR access</dd> 
<dt><b>strds</b>=<i>name[,</i><i>name</i>,...] <b>[required]</b></dt> 
<dd>Name of the input space time raster datasets</dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of the output space time vector dataset</dd> 
<dt><b>vector_output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of the new created vector map that stores the sampled values in different layers</dd> 
<dt><b>columns</b>=<i>string[,</i><i>string</i>,...] <b>[required]</b></dt> 
<dd>Names of the vector columns to be created and to store sampled raster values, one name for each STRDS</dd> 
<dt><b>where</b>=<i>sql_query</i></dt> 
<dd>WHERE conditions of SQL statement without ’where’ keyword <br/> Example: income &lt; 1000 and population &gt;= 10000</dd>
</dl><h2>DESCRIPTION</h2>
<p>The module <i>t.vect.observe.strds</i> is used to observe specific locations in a space time raster dataset over a period of time using vector points. The first input is a vector map layer with vector points. The second input is one or several space time raster datasets (STRDS) that should be sampled over time at the vector point positions. The space time raster dataset will be sampled over its whole temporal extent (from start to end). A column name must be specified for each input space time raster dataset.</p>
<p>The result is a new space time vector dataset that contains a single (new) vector map which links to as many time-stamped attribute tables as raster map layers are present in the input space time raster dataset. Hence, for each time step in the space time raster dataset a new attribute table is created. The GRASS Temporal Framework allows to time stamp attribute tables that can be linked to a single vector map layer.</p>
<p>The module <i>v.what.rast</i> is used internally for sampling the time stamped raster map layers. All sampled values of a single time stamped raster map layer are written into a new time stamped attribute table.</p>
<p>Use <i>t.vect.db.select</i> to print attribute values of the space time vector dataset to stdout.</p> <h2>EXAMPLE</h2>
<p>The example shows how to create a space time vector dataset and a vector layer starting from a point vector and a space time raster dataset: <br/>
</p>
<pre>t.vect.observe.strds input=precip_30ynormals_3d strds=tempmean_monthly \
                     output=precip_stations vect=precip_stations_monthly \
                     columns=month
t.info precip_stations type=stvds
 +-------------------- Space Time Vector Dataset -----------------------------+
 |                                                                            |
 +-------------------- Basic information -------------------------------------+
 | Id: ........................ precip_stations@climate_2009_2012
 | Name: ...................... precip_stations
 | Mapset: .................... climate_2009_2012
 | Creator: ................... lucadelu
 | Temporal type: ............. absolute
 | Creation time: ............. 2014-12-02 00:42:39.187615
 | Modification time:.......... 2014-12-02 00:42:55.215169
 | Semantic type:.............. mean
 +-------------------- Absolute time -----------------------------------------+
 | Start time:................. 2009-01-01 00:00:00
 | End time:................... 2013-01-01 00:00:00
 | Granularity:................ 1 month
 | Temporal type of maps:...... interval
 +-------------------- Spatial extent ----------------------------------------+
 | North:...................... 306221.830194
 | South:...................... 27606.895351
 | East:.. .................... 917004.829165
 | West:....................... 151768.568246
 | Top:........................ 1615.44
 | Bottom:..................... 2.4384
 +-------------------- Metadata information ----------------------------------+
 | Vector register table:...... vector_map_register_be074525097c4088997c9a1979f17065
 | Number of points ........... 6664
 | Number of lines ............ 0
 | Number of boundaries ....... 0
 | Number of centroids ........ 0
 | Number of faces ............ 0
 | Number of kernels .......... 0
 | Number of primitives ....... 6664
 | Number of nodes ............ 0
 | Number of areas ............ 0
 | Number of islands .......... 0
 | Number of holes ............ 0
 | Number of volumes .......... 0
 | Number of registered maps:.. 49
 |
 | Title:
 | Observaion of space time raster dataset(s) tempmean_monthly
 | Description:
 | Observation of space time raster dataset(s) tempmean_monthly with vector map precip_30ynormals_3d
 | Command history:
 | # 2014-12-02 00:42:39
 | t.vect.observe.strds input=&quot;precip_30ynormals_3d&quot;
 |     strds=&quot;tempmean_monthly&quot; output=&quot;precip_stations&quot;
 |     vect=&quot;precip_stations_monthly&quot; columns=&quot;month&quot;
 |
 +----------------------------------------------------------------------------+
v.info precip_stations_monthly
 +----------------------------------------------------------------------------+
 | Name:            precip_stations_monthly                                   |
 | Mapset:          climate_2009_2012                                         |
 | Project:         nc_spm_temporal_workshop                                  |
 | Database:        /grassdata                                                |
 | Title:           North Carolina 30 year precipitation normals (3D)         |
 | Map scale:       1:1                                                       |
 | Name of creator: neteler                                                   |
 | Organization:                                                              |
 | Source date:     Wed May  9 14:32:39 2007                                  |
 | Timestamp (first layer): none                                              |
 |----------------------------------------------------------------------------|
 | Map format:      native                                                    |
 |----------------------------------------------------------------------------|
 |   Type of map: vector (level: 2)                                           |
 |                                                                            |
 |   Number of points:       136             Number of centroids:  0          |
 |   Number of lines:        0               Number of boundaries: 0          |
 |   Number of areas:        0               Number of islands:    0          |
 |   Number of faces:        0               Number of kernels:    0          |
 |   Number of volumes:      0               Number of holes:      0          |
 |                                                                            |
 |   Map is 3D:              Yes                                              |
 |   Number of dblinks:      49                                               |
 |                                                                            |
 |   Projection: Lambert Conformal Conic                                      |
 |                                                                            |
 |               N:     306221.830194    S:      27606.895351                 |
 |               E:     917004.829165    W:     151768.568246                 |
 |               B:            2.4384    T:           1615.44                 |
 |                                                                            |
 |   Digitization threshold: 0                                                |
 |   Comment:                                                                 |
 |                                                                            |
 +----------------------------------------------------------------------------+
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>t.create,</i> <i>t.info,</i> <i>t.vect.db.select,</i> <i>t.vect.what.strds</i> <i></i></p> <h2>AUTHOR</h2>
<p>Sören Gebbert, Thünen Institute of Climate-Smart Agriculture</p> <h2>SOURCE CODE</h2>
<p>Available at: t.vect.observe.strds source code (history)</p>
<p>Latest change: Saturday Oct 11 04:38:40 2025 in commit: 3dd71f5fab83b72a2db2da959fe075c5b3b52200</p>
<p>Main index | Temporal index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
