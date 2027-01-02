---
title: "gleSetJoinStyle(3)"
name: "glesetjoinstyle"
section: "3"
letter: "g"
url: "/docs/linux/man/3-glesetjoinstyle/"
description: "gleSetJoinStyle, gleGetJoinStyle – Query and Set the GLE join style flags."
---

<p>gleSetJoinStyle, gleGetJoinStyle – Query and Set the GLE join style flags.</p> <h2>SYNTAX</h2>
<pre>void gleSetJoinStyle (int style);
int gleGetJoinStyle (void);</pre> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>style</i></dt> 
<dd>bitwise OR of flags</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Query and set the GLE join style flags. This word is a bitwise OR of the flags described below.</p>
<p>The initial join style is TUBE_JN_ANGLE | TUBE_JN_CAP | TUBE_NORM_FACET.</p>
<p><b>Extrusion Join Styles</b></p>
<dl> 
<dt><b>TUBE_JN_RAW</b></dt> 
<dd>Draw polycylinders, polycones, extrusions, etc. with no special treatment of the extrusion ends.</dd> 
<dt><b>TUBE_JN_ANGLE</b></dt> 
<dd>Draw polycylinders, polycones, extrusions, etc. by extending the different segments until they butt into each other with an angular style.</dd> 
<dt><b>TUBE_JN_CUT</b></dt> 
<dd>Draw polycylinders, polycones, extrusions, etc. by joining together the different segments and slicing off the joint at half the angle between the segments. A cap is drawn. Note that the slicing plane runs through the origin of the contour coordinate system. Thus, the amount of slice can be varied by offsetting the contour with respect to the origin. <p>Note that when two segments meet at a shallow angle, the cut join style will potentially shave off a whole lot of the contour, leading to &quot;surprising&quot; results...</p> </dd> 
<dt><b>TUBE_JN_ROUND</b></dt> 
<dd>Joints will be rounded. Strictly speaking, the part of the joint above the origin will be rounded. The part below the origin will come together in an angular join.</dd> 
<dt><b>TUBE_JN_MASK</b></dt> 
<dd>Mask bits. This can be used to mask off the bit field that defines the join style. <p><b>End Caps</b></p> </dd> 
<dt><b>TUBE_JN_CAP</b></dt> 
<dd>If this is set, a cap will be drawn at each end of the extrusion. <p><b>Automatic Normal Vector Generation</b></p> </dd> 
<dt><b>TUBE_NORM_FACET</b></dt> 
<dd>A normal vector is generated per facet. Useful for having an extrusion have a &quot;faceted&quot; look, such as when extruding a square -- each of the four sides of the square will look flat.</dd> 
<dt><b>TUBE_NORM_EDGE</b></dt> 
<dd>Normal vectors are generated so that they lie along edges. Useful for making angular things look rounded under lighting. For example, when extruding a hexagon and using this flag, the hexagonal extrusion will look (more like a) smooth perfectly round cylinder, rather than a six-sided shape.</dd> 
<dt><b>TUBE_NORM_PATH_EDGE</b></dt> 
<dd>Normal vectors are generated so that they both lie on edges, and so that they interpolate between neighboring segments. Useful for drawing &quot;spaghetti&quot; -- extrusions that follow a spline path. Because the spline path must be &quot;tessellated&quot; into small straight segments, each segment will look straight unless this flag is set.</dd> 
<dt><b>TUBE_NORM_MASK</b></dt> 
<dd>A mask useful for masking out the &quot;norm&quot; bits. <p><b>Closed or Open Contours</b></p> </dd> 
<dt><b>TUBE_CONTOUR_CLOSED</b></dt> 
<dd>If this bit is set, the contour will be treated as a &quot;closed&quot; contour, where the last point connects back up to the first. It is useful to set this flag when drawing closed shapes (such as extruded cylinders, star-shapes, I-Beams, etc. When drawing open extrusions (e.g. corrugated sheet metal), you DON'T want to set this flag.  </dd>
</dl> <h2>BUGS</h2>
<p>Multiple threads using GLE share a single global join style (although this should be easily fixable because GLE does use a centralized graphics context).</p>
 <h2>SEE ALSO</h2>
<p>gleExtrusion, gleTextureMode</p> <h2>AUTHOR</h2>
<p>Linas Vepstas (linas@linas.org)</p>
