---
title: "v.lrs.where(1)"
name: "v-lrs-where"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v-lrs-where/"
description: "v.lrs.where – Finds line id and real km+offset for given points in vector map using linear reference system."
---

<p><i></i><b>v.lrs.where</b> - Finds line id and real km+offset for given points in vector map using linear reference system.</p> <h2>KEYWORDS</h2>
<p>vector, linear reference system, network</p> <h2>SYNOPSIS</h2>
<p>v.lrs.where v.lrs.where --help v.lrs.where lines=name points=name [llayer=string] [player=string] [rsdriver=string] [rsdatabase=string] rstable=string [threshold=float] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>lines</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of input vector map <br/> Input vector map containing lines</dd> 
<dt><b>points</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of input vector map <br/> Input vector map containing points</dd> 
<dt><b>llayer</b>=<i>string</i></dt> 
<dd>Layer number or name <br/> Line layer <br/> Default: <i>1</i></dd> 
<dt><b>player</b>=<i>string</i></dt> 
<dd>Layer number or name <br/> Point layer <br/> Default: <i>1</i></dd> 
<dt><b>rsdriver</b>=<i>string</i></dt> 
<dd>Driver name for reference system table <br/> Options: <i>dbf, mysql, odbc, ogr, pg, sqlite</i> <br/> Default: <i>sqlite</i></dd> 
<dt><b>rsdatabase</b>=<i>string</i></dt> 
<dd>Database name for reference system table <br/> Default: <i>$GISDBASE/$LOCATION_NAME/$MAPSET/sqlite/sqlite.db</i></dd> 
<dt><b>rstable</b>=<i>string</i> <b>[required]</b></dt> 
<dd>Name of the reference system table</dd> 
<dt><b>threshold</b>=<i>float</i></dt> 
<dd>Maximum distance to nearest line <br/> Default: <i>1000</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>v.lrs.where</i> identifies line id and real milepost+offset for points in vector map using linear reference system.</p> <h2>EXAMPLE</h2>
<p>This example is written for the Spearfish dataset (it continues the example from <i>v.lrs.create</i>).</p>
<p>In this example, the ’route_lrs’ shall be queried for unknown positions (points, stored in the map <i>newpoints</i>) along the LRS: <br/>
</p>
<pre># generate query points
echo &quot;590866.15|4926737.0
590933|4927133&quot; | v.in.ascii out=newpoints
v.lrs.where lines=route_lrs points=newpoints rstable=route_lrs
pcat|lid|mpost|offset
pcat|lid|mpost|offset
1|22|4.000000+212.091461
2|22|6.000000+188.112093
# verification
g.region vector=route_lrs n=n+100 s=s-100 -p
d.erase
d.vect route_lrs
d.vect busstops disp=attr attr=cat size=10 bg=white lcol=blue yref=bottom
d.vect busstops icon=basic/circle fcol=blue
d.vect newpoints col=red
# measure distance to previous bus stop:
# use measuring tool in graphical user interface
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>v.lrs.where,</i> <i>v.lrs.segment,</i> <i>v.lrs.label</i> <i></i></p>
<p><i></i> <i>LRS tutorial,</i> <br/> Introducing the Linear Reference System in GRASS </p> <h2>AUTHORS</h2>
<p>Radim Blazek, ITC-irst/MPA Solutions <br/> Documentation update (based on above journal article and available fragments): Markus Neteler</p> <h2>SOURCE CODE</h2>
<p>Available at: v.lrs.where source code (history)</p>
<p>Latest change: Friday Feb 07 19:16:09 2025 in commit: a82a39f673b97fafcfce1604dc3e6015cb96487a</p>
<p>Main index | Vector index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
