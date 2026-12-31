---
title: "pathplan(3)"
name: "pathplan"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pathplan/"
description: "libpathplan – finds and smooths shortest paths"
---

<p><b>libpathplan</b> - finds and smooths shortest paths</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;graphviz/pathplan.h&gt;
typedef struct Pxy_t {
    double x, y;
} Pxy_t;
typedef struct Pxy_t Ppoint_t;
typedef struct Pxy_t Pvector_t;
typedef struct Ppoly_t {
    Ppoint_t *ps;
    int pn;
} Ppoly_t;
typedef Ppoly_t Ppolyline_t;
typedef struct Pedge_t {
    Ppoint_t a, b;
} Pedge_t;
typedef struct vconfig_s vconfig_t;
#define POLYID_NONE	
#define POLYID_UNKNOWN
int Pshortestpath(Ppoly_t *boundary, Ppoint_t endpoints[2], Ppolyline_t *output_route);
vconfig_t *Pobsopen(Ppoly_t **obstacles, int n_obstacles);
int Pobspath(vconfig_t *config, Ppoint_t p0, int poly0, Ppoint_t p1, int poly1, Ppolyline_t *output_route);
void Pobsclose(vconfig_t *config);
int Proutespline (Pedge_t *barriers, int n_barriers, Ppolyline_t input_route, Pvector_t endpoint_slopes[2],
	Ppolyline_t *output_route);
int Ppolybarriers(Ppoly_t **polys, int n_polys, Pedge_t **barriers, int *n_barriers);</code></pre><h2>DESCRIPTION</h2>
<p><b>libpathplan</b> provides functions for creating spline paths in the plane that are constrained by a polygonal boundary or obstacles to avoid. All polygons must be simple, but need not be convex.</p> <h3>int Pshortestpath(Ppoly_t *boundary, Ppoint_t endpoints[2], Ppolyline_t *output_route);</h3>
<p>The function <i>Pshortestpath</i> finds a shortest path between two points in a simple polygon. The polygon is specified by a list of its vertices, in either clockwise or counterclockwise order. You pass endpoints interior to the polygon boundary. A shortest path connecting the points that remains in the polygon is returned in <i>output_route</i>. If either endpoint does not lie in the polygon, -1 is returned; otherwise, 0 is returned on success. The array of points in <i>output_route</i> is static to the library. It should not be freed, and should be used before another call to <i>Pshortestpath</i>.</p> <h3>vconfig_t *Pobsopen(Ppoly_t **obstacles, int n_obstacles);</h3> <h3>Pobspath(vconfig_t *config, Ppoint_t p0, int poly0, Ppoint_t p1, int poly1, Ppolyline_t *output_route);</h3> <h3>void Pobsclose(vconfig_t *config);</h3>
<p>These functions find a shortest path between two points in the plane that contains polygonal obstacles (holes). <i>Pobsopen</i> creates a configuration (an opaque struct of type vconfig_t<i>) on a set of obstacles.</i> <i>The </i><i>n_obstacles</i><i> obstacles are given in the array </i><i>obstacles</i><i>;</i> <i>the points of each polygon should be in clockwise order.</i> <i>The function </i><i>Pobsclose</i><i> frees the data allocated in </i><i>Pobsopen</i><i>.</i></p>
<p>Pobspath<i> finds</i> <i>a shortest path between the endpoints that remains outside the</i> <i>obstacles. If the endpoints are known to lie inside obstacles,</i> <i>poly0</i> or poly1<i> should be set to the index in the</i> <i>obstacles</i> array. If an endpoint is definitely not inside an obstacle, then POLYID_NONE<i> should be passed. If the</i> <i>caller has not checked, then POLYID_UNKNOWN</i> should be passed, and the path library will perform the test. The resulting shortest path is returned in <i>output_route</i>. Note that this function does not provide for a boundary polygon. The array of points stored in <i>output_route</i> are allocated by the library, but should be freed by the user.</p> <h3>int Proutespline (Pedge_t *barriers, int n_barriers, Ppolyline_t input_route, Pvector_t endpoint_slopes[2], Ppolyline_t *output_route);</h3>
<p>This function fits a cubic B-spline curve to a polyline path. The curve is constructed to avoid a set of <i>n_barriers</i> barrier line segments specified in the array <i>barriers</i>. If you start with polygonal obstacles, you can supply each polygon's edges as part of the barrier list. The polyline input_route<i> provides a template for the final path; it</i> <i>is usually the output_route</i> of one of the shortest path finders, but it can be any simple path that doesn't cross any barrier segment. The input also allows the specification of desired slopes at the endpoints via <i>endpoint_slopes</i>. These are specified as vectors. For example, to have an angle of <i>T</i> at an endpoing, one could use <i>(cos(T),sin(T))</i>. A vector (0,0) means unconstrained slope. The output is returned in <i>output_route</i> and consists of the control points of the B-spline. The function return 0 on success; a return value of -1 indicates failure. The array of points in <i>output_route</i> is static to the library. It should not be freed, and should be used before another call to <i>Proutespline</i>.</p> <h3>int Ppolybarriers(Ppoly_t **polys, int n_polys, Pedge_t **barriers, int *n_barriers);</h3>
<p>This is a utility function that converts an input list of polygons into an output list of barrier segments. The array of points in <i>barriers</i> is static to the library. It should not be freed, and should be used before another call to <i>Ppolybarriers</i>. The function returns 1 on success.</p> <h2>BUGS</h2>
<p>The function <i>Proutespline</i> does not guarantee that it will preserve the topology of the input path as regards the boundaries. For example, if some of the segments correspond to a small polygon, it may be possible that the final path has flipped over the obstacle.</p> <h2>AUTHORS</h2>
<p>David Dobkin (dpd@cs.princeton.edu), Eleftherios Koutsofios (ek@research.att.com), Emden Gansner (erg@research.att.com).</p>
