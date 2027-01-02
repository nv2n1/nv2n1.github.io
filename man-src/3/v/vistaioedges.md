---
title: "VistaIOEdges(3)"
name: "vistaioedges"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vistaioedges/"
description: "VistaIOEdges – edge set representation"
---

<p>VistaIOEdges – edge set representation</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;vistaio.h&gt;
VistaIOEdges edges;
VistaIOEdge edge;
VistaIOEdges VistaIOCreateEdges (int nrows, int ncolumns, int nedge_fields, int npoint_fields)
VistaIOEdge VistaIOAddEdge (VistaIOEdges edges, VistaIOFloat *edge_fields, int npoints, VistaIOFloat *points, VistaIOBoolean closed, VistaIOBoolean copy)
VistaIOEdges VistaIOCopyEdges (VistaIOEdges edges)
void VistaIODestroyEdges (VistaIOEdges edges)
int VistaIONEdgeFields (VistaIOEdges edges)
int VistaIONPointFields (VistaIOEdges edges)
int VistaIOEdgesNRows (VistaIOEdges edges)
int VistaIOEdgesNColumns (VistaIOEdges edges)
VistaIOAttrList VistaIOEdgesAttrList (VistaIOEdges edges)
int VistaIONEdges (VistaIOEdges edges)
VistaIOEdge VistaIOFirstEdge (VistaIOEdges edges)
VistaIOEdge VistaIONextEdge (VistaIOEdge edge)
VistaIOBoolean VistaIOEdgeExists (VistaIOEdge edge)
VistaIOBoolean VistaIOEdgeClosed (VistaIOEdge edge)
VistaIOFloat * VistaIOEdgeFields (VistaIOEdge edge)
int VistaIOEdgeNPoints (VistaIOEdge edge)
VistaIOFloat * VistaIOEdgePointArray (VistaIOEdge edge)</code></pre><h2>DESCRIPTION</h2> <h3>Introduction</h3>
<p>A Vista edge set is typically used to represent two-dimensional connected edge points or lines that have been extracted from images, but it can also be used to represent any sets of vectors of floating point values.</p>
<p>An edge set in memory is referred to by the C pointer type <b>VistaIOEdges</b>. In data files it's identified by the type name <b>edges</b>, and in memory, by the <b>VistaIORepnKind</b> code <b>VistaIOEdgesRepn</b>. Since it is a standard object type with built-in support in the Vista library, edge sets can be read from data files, written to data files, and manipulated as part of attribute lists by routines such as <b>VistaIOReadFile</b>(3), <b>VistaIOWriteFile</b>(3), and <b>VistaIOGetAttr</b>(3).</p>
<p>A single edge, a member of an edge set, is referred to by the C pointer type <b>VistaIOEdge</b>.</p> <h3>Data Structure</h3>
<p>The <b>VistaIOEdges</b> data structure heads a linked list of structures each representing one edge. An edge consists of an array of connected points along the edge, and each point contains a selected number of floating point values specifying its location and other properties. The edge itself may also have a selected number of floating point fields attached to it. The <b>VistaIOEdges</b> data structure also specifies the size of the display region in which the edges are to be displayed.</p>
<p>By convention, the first two values associated with each point give its x and y location within the display region, and the third value can be used to represent a measure of ``strength'' that may map to a variable display intensity. The coordinate system for display of edges assumes that the origin is at the lower left corner of the display region. An application is free to assign other meanings to the various point values (they can be used to represent arbitrary floating point vectors), but then of course they will not be suitable for viewing with the standard display utilities.</p> <h3>Accessing an Edge Set</h3>
<p>Vista data structures are accessed in an object-oriented style by macros and routines, with no need to know the details of the underlying C data structures. A macro that is described as ``accessing'' an attribute can be used either as an rvalue (e.g, on the right hand side of an assignment operator) or as an lvalue (on the left hand side of an assignment operator).</p>
<p><b>VistaIOCreateEdges</b> initializes and returns an empty edge set. The <i>nrows</i> and <i>ncolumns</i> arguments give the size of the display region (usually copied from the size of image from which the edges were derived). <i>nedge_fields</i> and <i>npoint_fields</i> give the number of floating point values that will be attached to each edge and point.</p>
<p><b>VistaIOAddEdge</b> adds a new edge to <i>edges</i>. <i>npoints</i> is the number of points in this edge. The field values for each of the points is given sequentially in the floating point array <i>points</i>. The values for the fields attached to this edge are given in <i>edge_fields</i>. <i>closed</i> is <small><b>TRUE</b></small> if this edge is closed (i.e., the last point connects back to the first point). If <i>copy</i> is <small><b>TRUE</b></small>, then a new copy is made of the point and field data so that their storage can be reused.</p>
<p><b>VistaIOCopyEdges</b> returns a copy of an edge set, made with newly-allocated storage.</p>
<p><b>VistaIODestroyEdges</b> releases the memory occupied by an edge set, including that occupied by all points and fields of each the edge.</p>
<p><b>VistaIONEdgeFields</b> returns the number of floating point fields that are attached to each edge. This number is established when the edge set is first created and must not be changed later.</p>
<p><b>VistaIONPointFields</b> returns the number of floating point fields that are attached to each point. By convention the first 2 fields are used to represent the x and y coordinates of the point. This number is established when the edge set is first created and must not be changed later.</p>
<p><b>VistaIOEdgesNRows</b> accesses the number of rows in the image from which the edge set was derived (i.e., it specifies the height of the display region).</p>
<p><b>VistaIOEdgesNColumns</b> accesses the number of columns in the image from which the edge set was derived (i.e., it specifies the width of the display region).</p>
<p><b>VistaIOEdgesAttrList</b> accesses the attribute list associated with an edge set.</p>
<p><b>VistaIONEdges</b> returns the number of edges currently in an edge set.</p> <h3>Accessing an Individual Edge</h3>
<p><b>VistaIOFirstEdge</b> returns the first edge in the linked list of edge records associated with an edge set.</p>
<p><b>VistaIONextEdge</b> returns the next edge in a set of edges. (The edges are chained in a linked list.)</p>
<p><b>VistaIOEdgeExists</b> returns <small><b>FALSE</b></small> if the edge pointer, <i>edge</i>, does not point to an edge. This is used to detect the end of the linked list when traversing through an edge set.</p>
<p><b>VistaIOEdgeClosed</b> returns <small><b>TRUE</b></small> if the edge, <i>edge</i>, is closed (i.e., its last point connects back to its first point).</p>
<p><b>VistaIOEdgeFields</b> returns the array of floating point values for the fields attached to an edge.</p>
<p><b>VistaIOEdgeNPoints</b> returns the number of points in an edge.</p>
<p><b>VistaIOEdgePointArray</b> returns a two-dimensional array, in which the first dimensionthe points and the second indexes each point fields.</p> <h3>VistaIOEdges Representation in a Vista Data File</h3>
<pre><b></b><i>attribute-name</i><b>: edges {</b></pre> <pre>nedges: <i>nedges</i>
npoints: <i>npoints</i>
nedge_fields: <i>nedge-fields</i>
npoint_fields: <i>npoint-fields</i>
nrows: <i>nrows</i>
ncolumns: <i>ncolumns</i>
data: <i>data-offset</i>
length: <i>data-length</i>
<i>other attributes</i></pre> <pre>}</pre>
<p>The attributes listed above are the same as those accessed by the corresponding macros, with the exception of <b>npoints</b> which refers to the total number of points in all edges in this edge set.</p>
<p>The binary data is simply a sequence of 32-bit floating point numbers in IEEE standard format. Data is present for each edge, in sequence. The first value for an edge specifies the number of points, <i>n</i>, in the edge; it is negated if the edge is closed. This is followed by <i>nedge_fields</i> edge field values, then <i>n</i> vectors of <i>npoint_fields</i> point field values.</p> <h2>EXAMPLES</h2>
<p>This code fragment iterates over the edges in an edge set and over the points in each edge while printing the first field of each point:</p>

 <pre>for (e = VistaIOFirstEdge(edges); VistaIOEdgeExists(e); e = VistaIONextEdge(e))</pre> <pre>for (i = 0; i &lt; VistaIOEdgeNPoints(e); i++)</pre> <pre>printf(&quot;%f &quot;, (float) VistaIOEdgePointArray(e)[i][0]);</pre>  <h2>SEE ALSO</h2>
<p><b>VistaIOattribute</b>(3)</p>
 <h2>AUTHOR</h2>
<p>David Lowe &lt;lowe@cs.ubc.ca&gt;</p>
<p>Adaption to vistaio: Gert Wollny &lt;gw.fossdev@gmail.com&gt;</p> <h2>LIST OF ROUTINES</h2>
<p>The following table summarizes other Vista library routines that operate on edge sets. Each routine is documented elsewhere, by a section 3 man page named for the routine.</p> <dl> 
<dt><b>VistaIOReadEdges</b></dt> 
<dd>Read sets of edges from a Vista data file.</dd> 
<dt><b>VistaIOWriteEdges</b></dt> 
<dd>Write sets of edges to a Vista data file.</dd> 
<dt><b>VistaIOLinkImage</b></dt> 
<dd>Create an edge set by linking connected, non-zero image pixels.</dd>
</dl>
