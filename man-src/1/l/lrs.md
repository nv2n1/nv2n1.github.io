---
title: "lrs(1)"
name: "lrs"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lrs/"
description: "LRS – Toolset for LRS (Linear Referencing System)"
---

<p><i></i><b>LRS</b> - Toolset for LRS (Linear Referencing System)</p> <h2>DESCRIPTION</h2>
<p>A Linear Referencing System (LRS) is a system where features (points or segments) are localized by a measure along a linear element. The LRS can be used to reference events for any network of linear features, for example roads, railways, rivers, pipelines, electric and telephone lines, water and sewer networks. An event is defined in LRS by a route ID and a measure. A route is a path on the network, usually composed from more features in the input map. Events can be either points or lines (segments).</p>
<p>LRS is created from input lines and points in vector map. Points - MP (mileposts) must have attached attributes specifying line and distance. The distances from the beginning of the linear feature in real world are specified by MP+offset. Typically, MP is in kilometers and offset in meters.</p>
<p>The implementation of LRS in GRASS has some particularities.</p> <h3>Double referenced system</h3>
<p>This feature gives a possibility to continue to use most of old mileposts if only small part of linear object in real world has changed. Example: <br/>
</p>
<pre>--- road (linear feature)
 +   MP (milepost, point, distance from the beginning in km)
</pre>
<p>Old situation: <br/>
</p>
<pre>+----+----+----+----+----+
0    2    3    4    5    6
</pre>
<p>New situation (for example a new bypass around the village) <br/>
</p>
<pre>          ?    ?
          +----+
          |    |
          |    |
+----+----+    +----+----+
0    2    3    4    5    6
</pre>
<p>The segment between km 3 and 4 is now longer, it is now 3 km not 1 km as in old version. It would be expensive to change also all MP &gt;= 4, but we cannot use km 4 twice. It is possible to use another notation for the new segment, we reference the segment from the kilometer 3, using only offset. <br/>
</p>
<pre>      3+1000  3+2000
          +----+
          |    |
          |    |
+----+----+    +----+----+
0    2    3  3+3000 5    6
               4
</pre>
<p>This way, there is no ambiguity and minimal changes are needed. But the MP 4 is no more the end of segment 3 - 4 but the end of segment 3+2000 - 3+3000. This information must be entered to the system and it is done by optional MP attributes:</p> <ul> <li>end_mp - end MP</li> <li>end_off - end offset</li>
</ul><p>In this case original MP on km 4 will have these attributes:
</p><pre>start_mp:  4
start_off: 0
end_mp:    3
end_off:   3000
</pre>
<p>Because each MP can keep 2 values (start, end) it is called ’double’ referenced LRS.</p>
<p>To avoid potential confusion, MP values are limited to integers only. It would be ambiguous to have for example segments 3.500 - 3.500+200 and 3.600 - 3.600+200. The position 3+650 would fall into 2 segments, correct would be 3.600+50. That means, that MP must be the beginning of antonomous segment and all parts which becomes longer then before must be referenced from the last not changed MP.</p>
<p>The MP <i>start_mp</i> and <i>end_mp</i> columns must be decimal, but <i>v.lrs.create</i> takes only the decimal part, and adds its value to offset and prints a warning.</p>
<p>It is highly recommended to work with polylines instead of segmented vector lines. The command <i>v.build.polylines</i> creates this map structure.</p> <h3>LRS table structure</h3>
<table> <tr> <td><b>Attribute</b></td> <td> </td> <td><b>Type</b></td> <td> </td> <td><b>Description</b></td> </tr> <tr> <td>rsid</td> <td> </td> <td>integer</td> <td> </td> <td>reference segment ID, unique in the table</td> </tr> <tr> <td>lcat</td> <td> </td> <td>integer</td> <td> </td> <td>category of the line in the LRS map</td> </tr> <tr> <td>lid</td> <td> </td> <td>integer</td> <td> </td> <td>route ID (LID)</td> </tr> <tr> <td>start_map</td> <td> </td> <td>double precision</td> <td> </td> <td>distance measured along the line in LRS map from the beginning of the line to the beginning of the segment (absolute milepost distance)</td> </tr> <tr> <td>end_map</td> <td> </td> <td>double precision</td> <td> </td> <td>distance measured along the line in LRS map from the beginning of the line to the end of the segment (absolute distance of subsequent milepost)</td> </tr> <tr> <td>start_mp</td> <td> </td> <td>double precision</td> <td> </td> <td>milepost number assigned to the start of the segment</td> </tr> <tr> <td>start_off</td> <td> </td> <td>double precision</td> <td> </td> <td>distance from start_mp to the start of the segment measured along the physical object</td> </tr> <tr> <td>end_mp</td> <td> </td> <td>double precision</td> <td> </td> <td>milepost number assigned to the end of the segment</td> </tr> <tr> <td>end_off</td> <td> </td> <td>double precision</td> <td> </td> <td>distance from end_mp to end of the segment measured along the physical object</td> </tr> <tr> <td>end_type</td> <td> </td> <td>integer</td> <td> </td> <td>1: the same as specified for from_ ; 2: calculated from map along the line from previous MP; 3: defined by user</td> </tr>
</table> <h3>Available commands</h3> <ul> <li>v.lrs.create to create a linear referencing system,</li> <li>v.lrs.label to create stationing on the LRS,</li> <li>v.lrs.segment to create points/segments on LRS, and</li> <li>v.lrs.where to find line id and real km+offset for given points in vector map using linear referencing system.</li>
</ul> <h3>Input lines for v.lrs.segment and v.lrs.label</h3>
<p><i>v.lrs.create</i> joins all connected lines of the same line ID into one line, the LRS library and other modules using LRS expect this! LR_get_nearest_offset in the LRS library checks duplicate segments only by line_cat and map_offset, not by coordinates in map.</p> <h3>Duplicate positions</h3>
<p>It can happen that one offset appears on 2 different lines: <br/>
</p>
<pre>------1-------     --------2------
+0.0            +1.0              +2.0
</pre>
<p>In this case, the module gives error because the position results in 2 points.</p>
<p>It can be also intended, for example a part of the road is shared with another one, but MP are used only for one: <br/>
</p>
<pre> + road1/km15         + road1/km22
  \                  /
   \ road1/km17     / road1/km20
    +--------------+
   / road2/km52     \ road2/km52
  /                  \
 + road2/km50         + road2/km54
</pre> <h2>NOTES</h2>
<p>Explanations of selected options:</p> <ul> <li>llayer: vector layer in line map (usually 1; see vectorintro for &quot;layer&quot; concept)</li> <li>player: vector layer in point map (usually 1; see vectorintro for &quot;layer&quot; concept)</li> <li>rsdriver: Driver name for LRS table - DBMI SQL driver (dbf, pg, mysql, sqlite, etc)</li> <li>rsdatabase: Database name for LRS table - DBMI SQL database name (e.g., &quot;lrsdb&quot;)</li> <li>rstable: Name of the LRS table - DBMI SQL table name (e.g., &quot;streamslrs&quot;)</li>
</ul> <h2>SEE ALSO</h2>
<p><i>R. Blazek, 2004, Introducing the Linear Reference System in GRASS, Bangkok, GRASS User Conf. Proc.</i> <br/> <i>R. Blazek, 2005, Introducing the Linear Reference System in GRASS, International Journal of Geoinformatics, Vol. 1(3), pp. 95-100</i> <br/>
</p>
<p><i></i> <i>v.build.polylines,</i> <i>v.lrs.create,</i> <i>v.lrs.segment,</i> <i>v.lrs.where,</i> <i>v.lrs.label</i> <i></i></p> <h2>AUTHORS</h2>
<p>Radim Blazek, ITC-irst/MPA Solutions Trento <br/> Documentation update (based on above journal article and available fragments): Markus Neteler</p> <h2>SOURCE CODE</h2>
<p>Available at: LRS source code (history)</p>
<p>Accessed: Friday May 08 10:38:24 2026</p>
<p>Main index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
