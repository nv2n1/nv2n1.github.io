---
title: "GD::Polyline(3)"
name: "gd-polyline"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gd-polyline/"
description: "GD::Polyline – Polyline object and Polygon utilities (including splines) for use with GD"
---

<p>GD::Polyline – Polyline object and Polygon utilities (including splines) for use with GD</p> <h2>SYNOPSIS</h2>
<pre><code>        use GD;
        use GD::Polyline;
        # create an image
        $image = GD::Image-&gt;new (500,300);
        $white  = $image-&gt;colorAllocate(255,255,255);
        $black  = $image-&gt;colorAllocate(  0,  0,  0);
        $red    = $image-&gt;colorAllocate(255,  0,  0);
        # create a new polyline
        $polyline = GD::Polyline-&gt;new;
        # add some points
        $polyline-&gt;addPt(  0,  0);
        $polyline-&gt;addPt(  0,100);
        $polyline-&gt;addPt( 50,125);
        $polyline-&gt;addPt(100,  0);
        # polylines can use polygon methods (and vice versa)
        $polyline-&gt;offset(200,100);
        # rotate 60 degrees, about the centroid
        $polyline-&gt;rotate(3.14159/3, $polyline-&gt;centroid());
        # scale about the centroid
        $polyline-&gt;scale(1.5, 2, $polyline-&gt;centroid());
        # draw the polyline
        $image-&gt;polydraw($polyline,$black);
        # create a spline, which is also a polyine
        $spline = $polyline-&gt;addControlPoints-&gt;toSpline;
        $image-&gt;polydraw($spline,$red);
        # output the png
        binmode STDOUT;
        print $image-&gt;png;</code></pre><h2>DESCRIPTION</h2>
<p><b>Polyline.pm</b> extends the GD module by allowing you to create polylines. Think of a polyline as &quot;an open polygon&quot;, that is, the last vertex is not connected to the first vertex (unless you expressly add the same value as both points).</p>
<p>For the remainder of this doc, &quot;polyline&quot; will refer to a GD::Polyline, &quot;polygon&quot; will refer to a GD::Polygon that is not a polyline, and &quot;polything&quot; and &quot;$poly&quot; may be either.</p>
<p>The big feature added to GD by this module is the means to create splines, which are approximations to curves.</p> <h2>The Polyline Object</h2>
<p>GD::Polyline defines the following class:</p>
<dl> 
<dt>&quot;GD::Polyline&quot;</dt> 
<dd>A polyline object, used for storing lists of vertices prior to rendering a polyline into an image.</dd> 
<dt>&quot;new&quot;</dt> 
<dd>&quot;GD::Polyline-&gt;new&quot; <i>class method</i> <p>Create an empty polyline with no vertices.</p>  <pre>        $polyline = GD::Polyline-&gt;new;
        $polyline-&gt;addPt(  0,  0);
        $polyline-&gt;addPt(  0,100);
        $polyline-&gt;addPt( 50,100);
        $polyline-&gt;addPt(100,  0);
        $image-&gt;polydraw($polyline,$black);
    </pre> <p>In fact GD::Polyline is a subclass of GD::Polygon, so all polygon methods (such as <b>offset</b> and <b>transform</b>) may be used on polylines. Some new methods have thus been added to GD::Polygon (such as <b>rotate</b>) and a few updated/modified/enhanced (such as <b>scale</b>) <i>in this module</i>. See section &quot;New or Updated GD::Polygon Methods&quot; for more info.</p> </dd>
</dl>
<p>Note that this module is very &quot;young&quot; and should be considered subject to change in future releases, and/or possibly folded in to the existing polygon object and/or GD module.</p> <h2>Updated Polygon Methods</h2>
<p>The following methods (defined in GD.pm) are OVERRIDDEN if you use this module.</p>
<p>All effort has been made to provide 100% backward compatibility, but if you can confirm that has not been achieved, please consider that a bug and let the the author of Polyline.pm know.</p>
<dl> 
<dt>&quot;scale&quot;</dt> 
<dd>&quot;$poly-&gt;scale($sx, $sy, $cx, $cy)&quot; <i>object method -- UPDATE to GD::Polygon::scale</i> <p>Scale a polything in along x-axis by $sx and along the y-axis by $sy, about centery point ($cx, $cy).</p> <p>Center point ($cx, $cy) is optional -- if these are omitted, the function will scale about the origin.</p> <p>To flip a polything, use a scale factor of -1. For example, to flip the polything top to bottom about line y = 100, use:</p>  <pre>        $poly-&gt;scale(1, -1, 0, 100);
    </pre> </dd>
</dl> <h2>New Polygon Methods</h2>
<p>The following methods are added to GD::Polygon, and thus can be used by polygons and polylines.</p>
<p>Don't forget: a polyline is a GD::Polygon, so GD::Polygon methods like <b>offset()</b> can be used, and they can be used in GD::Image methods like <b>filledPolygon()</b>.</p>
<dl> 
<dt>&quot;rotate&quot;</dt> 
<dd>&quot;$poly-&gt;rotate($angle, $cx, $cy)&quot; <i>object method</i> <p>Rotate a polything through $angle (clockwise, in radians) about center point ($cx, $cy).</p> <p>Center point ($cx, $cy) is optional -- if these are omitted, the function will rotate about the origin</p> <p>In this function and other angle-oriented functions in GD::Polyline, positive $angle corresponds to clockwise rotation. This is opposite of the usual Cartesian sense, but that is because the raster is opposite of the usual Cartesian sense in that the y-axis goes &quot;down&quot;.</p> </dd> 
<dt>&quot;centroid&quot;</dt> 
<dd>&quot;($cx, $cy) = $poly-&gt;centroid($scale)&quot; <i>object method</i> <p>Calculate and return ($cx, $cy), the centroid of the vertices of the polything. For example, to rotate something 180 degrees about it's centroid:</p>  <pre>        $poly-&gt;rotate(3.14159, $poly-&gt;centroid());
    </pre> <p>$scale is optional; if supplied, $cx and $cy are multiplied by $scale before returning. The main use of this is to shift an polything to the origin like this:</p>  <pre>        $poly-&gt;offset($poly-&gt;centroid(-1));
    </pre> </dd> 
<dt>&quot;segLength&quot;</dt> 
<dd>&quot;@segLengths = $poly-&gt;segLength()&quot; <i>object method</i> <p>In array context, returns an array the lengths of the segments in the polything. Segment n is the segment from vertex n to vertex n+1. Polygons have as many segments as vertices; polylines have one fewer.</p> <p>In a scalar context, returns the sum of the array that would have been returned in the array context.</p> </dd> 
<dt>&quot;segAngle&quot;</dt> 
<dd>&quot;@segAngles = $poly-&gt;segAngle()&quot; <i>object method</i> <p>Returns an array the angles of each segment from the x-axis. Segment n is the segment from vertex n to vertex n+1. Polygons have as many segments as vertices; polylines have one fewer.</p> <p>Returned angles will be on the interval 0 &lt;= $angle &lt; 2 * pi and angles increase in a clockwise direction.</p> </dd> 
<dt>&quot;vertexAngle&quot;</dt> 
<dd>&quot;@vertexAngles = $poly-&gt;vertexAngle()&quot; <i>object method</i> <p>Returns an array of the angles between the segment into and out of each vertex. For polylines, the vertex angle at vertex 0 and the last vertex are not defined; however $vertexAngle[0] will be undef so that $vertexAngle[1] will correspond to vertex 1.</p> <p>Returned angles will be on the interval 0 &lt;= $angle &lt; 2 * pi and angles increase in a clockwise direction.</p> <p>Note that this calculation does not attempt to figure out the &quot;interior&quot; angle with respect to &quot;inside&quot; or &quot;outside&quot; the polygon, but rather, just the angle between the adjacent segments in a clockwise sense. Thus a polygon with all right angles will have vertex angles of either pi/2 or 3*pi/2, depending on the way the polygon was &quot;wound&quot;.</p> </dd> 
<dt>&quot;toSpline&quot;</dt> 
<dd>&quot;$poly-&gt;toSpline()&quot; <i>object method &amp; factory method</i> <p>Create a new polything which is a reasonably smooth curve using cubic spline algorithms, often referred to as Bezier curves. The &quot;source&quot; polything is called the &quot;control polything&quot;. If it is a polyline, the control polyline must have 4, 7, 10, or some number of vertices of equal to 3n+1. If it is a polygon, the control polygon must have 3, 6, 9, or some number of vertices of equal to 3n.</p>  <pre>        $spline = $poly-&gt;toSpline();
        $image-&gt;polydraw($spline,$red);
    </pre> <p>In brief, groups of four points from the control polyline are considered &quot;control points&quot; for a given portion of the spline: the first and fourth are &quot;anchor points&quot;, and the spline passes through them; the second and third are &quot;director points&quot;. The spline does not pass through director points, however the spline is tangent to the line segment from anchor point to adjacent director point.</p> <p>The next portion of the spline reuses the previous portion's last anchor point. The spline will have a cusp (non-continuous slope) at an anchor point, unless the anchor points and its adjacent director point are colinear.</p> <p>In the current implementation, <b>toSpline()</b> return a fixed number of segments in the returned polyline per set-of-four control points. In the future, this and other parameters of the algorithm may be configurable.</p> </dd> 
<dt>&quot;addControlPoints&quot;</dt> 
<dd>&quot;$polyline-&gt;addControlPoints()&quot; <i>object method &amp; factory method</i> <p>So you say: &quot;OK. Splines sound cool. But how can I get my anchor points and its adjacent director point to be colinear so that I have a nice smooth curves from my polyline?&quot; Relax! For The Lazy: <b>addControlPoints()</b> to the rescue.</p> <p><b>addControlPoints()</b> returns a polyline that can serve as the control polyline for <b>toSpline()</b>, which returns another polyline which is the spline. Is your head spinning yet? Think of it this way:</p> </dd>
</dl> <dl> 
<dt>+</dt> 
<dd>If you have a polyline, and you have already put your control points where you want them, call <b>toSpline()</b> directly. Remember, only every third vertex will be &quot;on&quot; the spline. <p>You get something that looks like the spline &quot;inscribed&quot; inside the control polyline.</p> </dd> 
<dt>+</dt> 
<dd>If you have a polyline, and you want all of its vertices on the resulting spline, call <b>addControlPoints()</b> and then <b>toSpline()</b>:  <pre>        $control = $polyline-&gt;addControlPoints();
        $spline  = $control-&gt;toSpline();
        $image-&gt;polyline($spline,$red);
    </pre> <p>You get something that looks like the control polyline &quot;inscribed&quot; inside the spline.</p> </dd>
</dl> <p>Adding &quot;good&quot; control points is subjective; this particular algorithm reveals its author's tastes. In the future, you may be able to alter the taste slightly via parameters to the algorithm. For The Hubristic: please build a better one!</p>
<p>And for The Impatient: note that <b>addControlPoints()</b> returns a polyline, so you can pile up the call like this, if you'd like:</p>

<pre>        $image-&gt;polyline($polyline-&gt;addControlPoints()-&gt;toSpline(),$mauve);
</pre> <h2>New GD::Image Methods</h2>
<dl> 
<dt>&quot;polyline&quot;</dt> 
<dd>&quot;$image-&gt;polyline(polyline,color)&quot; <i>object method</i>  <pre>        $image-&gt;polyline($polyline,$black)
    </pre> <p>This draws a polyline with the specified color. Both real color indexes and the special colors gdBrushed, gdStyled and gdStyledBrushed can be specified.</p> <p>Neither the <b>polyline()</b> method or the <b>polygon()</b> method are very picky: you can call either method with either a GD::Polygon or a GD::Polyline. The <i>method</i> determines if the shape is &quot;closed&quot; or &quot;open&quot; as drawn, <i>not</i> the object type.</p> </dd> 
<dt>&quot;polydraw&quot;</dt> 
<dd>&quot;$image-&gt;polydraw(polything,color)&quot; <i>object method</i>  <pre>        $image-&gt;polydraw($poly,$black)
    </pre> <p>This method draws the polything as expected (polygons are closed, polylines are open) by simply checking the object type and calling either $image-&gt;<b>polygon()</b> or $image-&gt;<b>polyline()</b>.</p> </dd>
</dl> <h2>Examples</h2>
<p>Please see file &quot;polyline-examples.pl&quot; that is included with the distribution.</p> <h2>See Also</h2>
<p>For more info on Bezier splines, see http://www.webreference.com/dlab/9902/bezier.html.</p> <h2>Future Features</h2>
<p>On the drawing board are additional features such as:</p>

<pre>        - polygon winding algorithms (to determine if a point is &quot;inside&quot; or &quot;outside&quot; the polygon)
        - new polygon from bounding box
        - find bounding polygon (tightest fitting simple convex polygon for a given set of vertices)
        - addPts() method to add many points at once
        - clone() method for polygon
        - functions to interwork GD with SVG
</pre>
<p>Please provide input on other possible features you'd like to see.</p> <h2>Author</h2>
<p>This module has been written by Daniel J. Harasty. Please send questions, comments, complaints, and kudos to him at harasty@cpan.org.</p>
<p>Thanks to Lincoln Stein for input and patience with me and this, my first CPAN contribution.</p> <h2>Copyright Information</h2>
<p>The Polyline.pm module is copyright 2002, Daniel J. Harasty. It is distributed under the same terms as Perl itself. See the &quot;Artistic License&quot; in the Perl source code distribution for licensing terms.</p>
<p>The latest version of Polyline.pm is available at your favorite CPAN repository and/or along with GD.pm by Lincoln D. Stein at http://stein.cshl.org/WWW/software/GD.</p>
