---
title: "polymerge(1)"
name: "polymerge"
section: "1"
letter: "p"
url: "/docs/linux/man/1-polymerge/"
description: "polymerge – merge coincident vertices, collinear edges, coplanar faces in an OOGL OFF object"
---

<p>polymerge – merge coincident vertices, collinear edges, coplanar faces in an OOGL OFF object</p> <h2>SYNOPSIS</h2>
<pre><code>polymerge [-v vertex_thresh] [-e edge_thresh] [-f face_thresh] [-V] [-E] [-F] [-d] [-b] [inputfile.off]</code></pre><h2>DESCRIPTION</h2>
<p><i>Polymerge</i> eliminates redundancies from polyhedral objects in OOGL's OFF format, and writes another OFF object to its standard output. (Optionally it can produce instead an input file for Brakke's Evolver.) Specifically, it combines nearly-coincident vertices, nearly-collinear edges, and nearly-coplanar faces. Vertices which aren't used on any face are deleted, as are faces with less than three vertices. Thresholds for approximate equality are adjustable from the command line. Options are:</p>
<dl> 
<dt><b>-v</b> <i>vertex_thresh</i></dt> 
<dd>Merge vertices when they're closer than <i>vertex_thresh</i> apart; the default is .00001.</dd> 
<dt><b>-V</b></dt> 
<dd>Don't attempt to merge vertices.</dd> 
<dt><b>-e</b> <i>edge_thresh</i></dt> 
<dd>Merge edges where |sin(vertex_angle)| &lt; <i>edge_thresh</i>; the default is When edges are merged, the corresponding vertex is removed.</dd> 
<dt><b>-E</b></dt> 
<dd>Don't attempt to merge edges. (4OFF edges are never merged.)</dd> 
<dt><b>-f</b> <i>face_thresh</i></dt> 
<dd>Merge faces sharing an edge where the faces are nearly coplanar: when |sin(angle_between_face_normal_vectors)| &lt; <i>face_thresh</i>. The default is .03, or about two degrees. Note that merging can create faces which are concave polygons.</dd> 
<dt><b>-F</b></dt> 
<dd>Don't attempt to merge faces. (4OFF faces are never merged.)</dd> 
<dt><b>-b</b></dt> 
<dd>Produce an output file in .fe format for Brakke's Surface Evolver, instead of a new OFF file.</dd> 
<dt><b>-d</b></dt> 
<dd>Include debugging information as comments in the new OFF object. The comments indicate which vertices and faces in the original object correspond to which in the new one. Messages include:</dd> 
<dt># Vtx <i>nnn</i>-&gt;<i>mmm</i></dt> 
<dd>Merged vertices <i>nnn</i> and <i>mmm</i> (both indices in the original object).</dd> 
<dt># Merged face <i>nnn</i> into <i>mmm</i> (vertices <i>vvv</i> <i>www</i>) n1.n2 <i>s</i></dt> 
<dd>Faces <i>nnn</i> and <i>mmm</i> in the original object were merged; their common edge joined original vertices <i>vvv</i> and <i>www</i>. The cosine of the angle between the face normals was <i>s</i>.</dd> 
<dt><i>vertex coordinates</i> # <i>newvertno</i> [<i>order</i>] # <i>oldvertno</i></dt> 
<dd>Each vertex written appears with its new index, its order (number of edges touching that vertex), and its old index (index of a corresponding vertex in the original object).</dd> 
<dt><i>face description</i> # <i>oldvertno ...</i></dt> 
<dd>For each new face, with <i>N</i> vertices after reduction, the comment indicates <i>N</i> corresponding vertices in the original object.</dd>
</dl> <h2>AUTHOR</h2>
<p>Stuart Levy, Geometry Center, University of Minnesota</p> <h2>SEE ALSO</h2>
<p>anytooff(1), offconsol(1)</p> <h2>BUGS</h2>
<p>Coplanar faces are merged even if they were assigned different colors. Should be able to handle binary OFF objects, but this hasn't been tested.</p>
