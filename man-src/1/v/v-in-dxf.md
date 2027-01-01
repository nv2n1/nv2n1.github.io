---
title: "v.in.dxf(1)"
name: "v-in-dxf"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v-in-dxf/"
description: "v.in.dxf – Converts file in DXF format to GRASS vector map."
---

<p><i></i><b>v.in.dxf</b> - Converts file in DXF format to GRASS vector map.</p> <h2>KEYWORDS</h2>
<p>vector, import, DXF, level1</p> <h2>SYNOPSIS</h2>
<p>v.in.dxf v.in.dxf --help v.in.dxf [-etbfli1] input=name output=name [layers=string[,string,...]] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-e</b></dt> 
<dd>Ignore the map extent of DXF file</dd> 
<dt><b>-t</b></dt> 
<dd>Do not create attribute table</dd> 
<dt><b>-b</b></dt> 
<dd>Do not build topology <br/> Advantageous when handling a large number of points</dd> 
<dt><b>-f</b></dt> 
<dd>Import polyface meshes as 3D wire frame</dd> 
<dt><b>-l</b></dt> 
<dd>List available DXF layers and exit</dd> 
<dt><b>-i</b></dt> 
<dd>Invert selection by DXF layers (don’t import layers in list)</dd> 
<dt><b>-1</b></dt> 
<dd>Import all objects into one layer</dd> 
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
<dd>Path to input DXF file</dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output vector map</dd> 
<dt><b>layers</b>=<i>string[,</i><i>string</i>,...]</dt> 
<dd>List of DXF layers to import (default: all)</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>v.in.dxf</i> converts DXF format CAD files to GRASS vector format. The following graphical objects (DXF entities) are supported:</p> <dl> 
<dt>•</dt> 
<dd>point</dd>
</dl> <dl> 
<dt>•</dt> 
<dd><b>DXF POINT</b></dd>
</dl> <dl> 
<dt>•</dt> 
<dd>line</dd>
</dl> <ul> <li><b>DXF LINE</b></li> <li><b>DXF POLYLINE</b></li> <li><b>DXF LWPOLYLINE</b></li> <li><b>DXF ARC</b></li> <li><b>DXF CIRCLE</b></li> <li><b>DXF TEXT</b></li>
</ul> <dl> 
<dt>•</dt> 
<dd>face</dd>
</dl> <ul> <li><b>DXF POLYFACE MESHES</b></li> <li><b>DXF 3DFACE</b></li>
</ul><p>Table and column names are changed to lowercase characters for easier SQL usage (lowercase table/column names avoid the need to quote them if the attribute table is stored in a SQL DBMS such as PostgreSQL).</p><p>The &quot;layer&quot; column will contain the name(s) of the DXF input layer(s). The DXF entity type string will be stored in the &quot;entity&quot; column as uppercase.</p>
<p>The &quot;handle&quot; column can be used to store small bits of data associated with any entity in the DXF file (i.e., entity handle or unique object identifiers in the layer). The entity handle is a &quot;text string of up to 16 hexadecimal digits&quot;, which is a 64-bit integer (currently not supported by GRASS database drivers). For text type entities, the text value will be stored in the &quot;label&quot; column of the GRASS vector output map. Neither the &quot;handle&quot; nor &quot;label&quot; column is mandatory.</p> <h2>REFERENCES</h2>
<p>AutoCad DXF (from Wikipedia, the free encyclopedia) <br/> DXF References (Autodesk-supplied documentation)</p> <h2>SEE ALSO</h2>
<p><i></i> <i>v.out.dxf,</i> <i>v.in.ogr,</i> <i>v.out.ogr</i> <i></i></p>
<p><i></i> <i>How-to import DXF files in wxGUI (from GRASS User Wiki)</i> <i></i></p> <h2>AUTHORS</h2>
<p>Original written by Chuck Ehlschlaeger, 6/1989 <br/> Revised by Dave Gerdes, 12/1989 <br/> US Army Construction Engineering Research Lab</p>
<p>Updated for GRASS 6 and 3D support. Huidae Cho, 3/2006 <br/> With minor additions by Benjamin Ducke (Oxford Archaeology), 4/2009</p> <h2>SOURCE CODE</h2>
<p>Available at: v.in.dxf source code (history)</p>
<p>Latest change: Friday Apr 17 01:04:26 2026 in commit: 32a143358df26b2e518b03c7e0d79541e8d1e5b1</p>
<p>Main index | Vector index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
