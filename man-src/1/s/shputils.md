---
title: "shputils(1)"
name: "shputils"
section: "1"
letter: "s"
url: "/docs/linux/man/1-shputils/"
description: "shputils – shapefile utility"
---

<p><b>shputils</b> - shapefile utility</p>
<p>##SYNOPSIS <b>shputils</b> <i>in_shp_file</i> <i>out_shp_file</i> <i>args</i></p>
<p>##DESCRIPTION The program will append to an existing shape file or it will create a new file if needed. Only the items in the first output file will be preserved. When an item does not match with the append theme then the item might be placed to an existing item at the same position and type.</p>
<p>OTHER FUNCTIONS:</p>
<ul> <li>Describe all items in the dbase file (Use ALL for more than 5000 recs.)</li> <li>Select a group of shapes from a comma separated selection list.</li> <li>UnSelect a group of shapes from a comma separated selection list.</li> <li>Clip boundary extent or by theme boundary. Touch writes all the shapes that touch the boundary. Inside writes all the shapes that are completely within the boundary. Boundary clips are only the min and max of a theme boundary.</li> <li>Erase boundary extent or by theme boundary. Erase is the direct opposite of the Clip function.</li> <li>Change coordinate value units between meters and feet. There is no way to determine the input unit of a shape file. Skip this function if the shape file is already in the correct unit. Clip and Erase will be done before the unit is changed. A shift will be done after the unit is changed.</li> <li>Shift X and Y coordinates.</li>
</ul>
<dl> 
 

</dl>
<p>Finally,</p>
<p>There can only be one select or unselect in the command line.</p>
<p>There can only be one clip or erase in the command line. There can only be one unit and only one shift in the command line.</p>
<p>Examples:</p>
<p>shputils in.shp out.shp SELECT countycode 3,5,9,13,17,27</p>
<p>shputils in.shp out.shp CLIP 10 10 90 90 Touch FACTOR Meter Feet</p>
<p>shputils in.shp out.shp FACTOR Meter 3.0</p>
<p>shputils in.shp out.shp CLIP clip.shp Boundary Touch SHIFT 40 40</p>
<p>shputils in.shp out.shp SELECT co 112 CLIP clip.shp Boundary Touch</p>
<p>USAGE: shputils <i>DescribeShape</i> {ALL}</p>
<p>USAGE: shputils <i>InputShape</i> <i>OutShape|AppendShape</i></p>
<p>{ <i>FACTOR</i> <i>FEET|MILES|METERS|KM</i> <i>FEET|MILES|METERS|KM|factor</i> }</p>
<p>{ <i>SHIFT</i> <i>xshift</i> <i>yshift</i> }</p>
<p>{ <i>SELECT|UNSEL</i> <i>Item</i> <i>valuelist</i> }</p>
<p>{ <i>CLIP|ERASE</i> <i>xmin</i> <i>ymin</i> <i>xmax</i> <i>ymax</i> <i>TOUCH|INSIDE|CUT</i> }</p>
<p>{ <i>CLIP|ERASE</i> <i>theme</i> <i>BOUNDARY</i> <i>TOUCH|INSIDE|CUT</i> }</p>
<p>Note: CUT is not complete and does not create intersections. For more information read programmer comment.</p>
