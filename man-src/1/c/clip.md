---
title: "clip(1)"
name: "clip"
section: "1"
letter: "c"
url: "/docs/linux/man/1-clip/"
description: "clip – Clip an OOGL object against planes or other surfaces"
---

<p>clip – Clip an OOGL object against planes or other surfaces</p> <h2>SYNOPSIS</h2>
<pre><code>clip [-v axisx,y,z,...]
[-g value-or-point] [-l value-or-point]
[-s nstrips[,fraction]] [-e]
[-sph centerx,y,z,...] [-cyl centerx,y,z,...]
[ooglfile]</code></pre><h2>DESCRIPTION</h2>
<p><b>Clip</b>, adapted from Daeron Meyer's <b>ginsu</b> module, allows clipping an OOGL object against planes, spheres, or cylinders from the UNIX command line. Its input can come from a file or standard input; output is written to standard output.</p>
<p>Options specify a function of space position; the output is the portion of the object where the function is greater or less than some given value, or the portion lying between two values. Alternatively, an object can be sliced into equally-spaced strips. Objects may be of any dimension (but see the BUGS section).</p>
<p>Options are:</p>
<dl> 
<dt><b>-g</b> <i>value-or-point</i></dt> 
 
<dt><b>-l</b> <i>value-or-point</i></dt> 
<dd>Select the portion of the object where the function is greater than (<b>-g</b>) or less than (<b>-l</b>) the given value. If both are specified, the result is the portion of the object satisfying both conditions. <p>If, rather than a single number, the argument to <b>-l</b> or <b>-g</b> is a point (a series of x,y,z,... values separated by commas, with no embedded blanks), then the clipping surface is one chosen to pass through that point.</p> </dd> 
<dt><b>-v</b> <i>axisx,y,z,...</i></dt> 
<dd>Specifies a direction in space. For planar clipping (the default), it's the plane normal direction; the clipping function is the inner product between the direction vector and the point on the object. For cylindrical clipping, <b>-v</b> specifies the direction of the cylinder's axis; the clipping function is the distance from the axis.</dd> 
<dt><b>-sph</b> <i>centerx,y,z,...</i></dt> 
<dd>Clip against spheres centered on <i>x,y,z,...</i>. The clipping function is the distance from the given center. Coordinates must be separated by commas without intervening spaces.</dd> 
<dt><b>-cyl</b> <i>centerx,y,z,...</i></dt> 
<dd>Clip against cylinders with an axis passing through <i>centerx,y,z,...</i>, with axis direction given by the <b>-v</b> option. The clipping function is the distance from the axis.</dd> 
<dt><b>-s</b> <i>nslices</i>[,<i>fraction</i>]</dt> 
<dd>Clip an object into a series of <i>nslices</i> ribbons spanning its entire extent -- the range of function-values over the object. Part of each ribbon is omitted; the <i>fraction</i>, default .5, sets the width of the visible part of a ribbon compared to the ribbon period. There are a total of (<i>nslices</i>+<i>fraction</i>-1) ribbon periods across the object, so e.g. <b>-s 2,.5</b> slices the object into equal thirds, omitting the middle third. The output OOGL object is a LIST of OFFs, one per ribbon.</dd> 
<dt><b>-e</b></dt> 
<dd>Don't emit a clipped OOGL object, just print two numbers, listing the minimum and maximum function values for the object. If <b>-g</b> or <b>-l</b> clipping options are specified, the object is clipped before determining the function range. If none of the object remains, <b>clip</b> prints &quot;0 0&quot;.</dd>
</dl> <h2>EXAMPLES</h2>
<p>To extract the portion of an object lying below the x+y+z=1 plane:</p>
<p> <br/> clip -l 1 -v 1,1,1 file.oogl &gt; portion.oogl</p>
<p>To extract the portion of an object lying in the positive octant and below the x+y+z=1 plane, we can pipe multiple instances of <b>clip</b> together to find the intersection of several half-spaces:</p>
<p> <br/> clip -g 0 -v 1,0,0 file.oogl | \ <br/> clip -g 0 -v 0,1,0 | \ <br/> clip -g 0 -v 0,0,1 | \ <br/> clip -l 1 -v 1,1,1 &gt; portion.oogl</p>
<p>To find the region lying between two surfaces (either above one and below the other, or below the first and above the second), say the planes 2x + y -.5z = 1 and y + 2z = 0:</p>
<p> <br/> echo &quot;{ LIST&quot; <br/> clip -v 2,1,-.5 -g 1 file.oogl | clip -v 0,1,2 -l 0 <br/> clip -v 2,1,-.5 -l 1 file.oogl | clip -v 0,1,2 -g 0 <br/> echo &quot;}&quot;</p>
<p>We use pipelines to compute intersections, and a LIST to form their union.</p> <h2>SEE ALSO</h2>
<p>ginsu(1)</p> <h2>BUGS</h2>
<p>Uses anytooff(1) to convert input data to OFF format internally; this can lose information. The only arbitrary-dimensional form accepted at present is nOFF, not nSKEL or nMESH. However the four-dimensional 4OFF, 4QUAD, 4MESH, 4VECT, etc. formats should work.</p>
<p><b>Clip</b> really only clips edges. If a curved clipping surface cuts an edge twice, or removes only an interior portion of some polygon, <b>clip</b> misses it entirely. Clipping against a curved surface yields a straight edge (a chord of the ideal curved edge segment). This latter failing might be fixed someday.</p>
