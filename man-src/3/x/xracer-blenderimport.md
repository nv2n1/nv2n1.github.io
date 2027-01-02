---
title: "XRacer::BlenderImport(3)"
name: "xracer-blenderimport"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xracer-blenderimport/"
description: "XRacer::BlenderImport – Import files exported by xracer-blenderexport.py"
---

<p>XRacer::BlenderImport – Import files exported by xracer-blenderexport.py</p> <h2>SYNOPSIS</h2>
<pre><code>  use XRacer::BlenderImport;
  $world = parse XRacer::BlenderImport [ $filename ];
  $index = $world-&gt;add_vertex ($vertex);
  $verticesref = $world-&gt;get_vertices;
  %layerinfo = $world-&gt;get_layer_info;
  @objects = $world-&gt;get_meshes_in_layer ($layer);</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;XRacer::BlenderImport&quot; module contains functions for importing special XRacer-specific Blender files into Perl scripts. These Blender files have been previously exported by the &quot;xracer-blenderexport.py&quot; Python script for Blender.</p>
<p>The &quot;XRacer::BlenderImport&quot; module parses the &quot;blender.export&quot; file, cleans it up (removing multiple vertices, for example) and presents an internal <i>world</i> representation. The world is divided into layers (corresponding to the layers in the original Blender image), and in each of these layers is a set of meshes.</p> <h3>FUNDAMENTAL TYPES</h3>
<p>Vertices are stored in a global list, so that common vertices are only stored once. A vertex structure looks like this:</p>

<pre>  $vertex = { coords =&gt; [ $x, $y, $z, 0 ],
              texcoords =&gt; [ $u, $v ],
              normal =&gt; [ $nx, $ny, $nz, 0 ],
              colour =&gt; [ $r, $g, $b, $a ] };
</pre>
<p>The fields are (in order): the coordinates of the vertex, the texture coordinates, the normal vector at this point and the colour of the vertex.</p>
<p>Faces are stored simply as a list of vertex indices (relative to the global list of vertices). A face looks like this:</p>

<pre>  $face = { vertices =&gt; [ $index0, $index1, $index2, ... ] }
</pre>
<p>Faces have at least three vertices, and maybe more.</p>
<p>A mesh is a list of faces and additional information, such as the name of the mesh (object). A mesh structure looks like this:</p>

<pre>  $mesh = { name =&gt; $name,
            layer =&gt; $layer,
            faces =&gt; \@faces,
            material =&gt; [ $red, $green, $blue ],
            has_colours =&gt; $has_colours,
            has_texcoords =&gt; $has_texcoords,
            has_material =&gt; $has_material };
</pre>
<p>The fields are: the name of the mesh (or object), the layer on which the object exists, the list of faces, the material and then three flags which are passed to us from Blender: did the user supply vertex colours? did the user supply texture coordinates? and did the user supply a material?</p> <h2>CLASS METHODS</h2>
<dl> 
<dt>$world = parse XRacer::BlenderImport [ $filename ];</dt> 
<dd>Parse the import file $filename (or &quot;blender.export&quot; if no filename is given) and generate a <i>world</i> representation. If the file could not be parsed, then this function will print an error message and return &quot;undef&quot;.</dd>
</dl> <h2>OBJECT METHODS</h2>
<dl> 
<dt>$index = $world-&gt;add_vertex ($vertex)</dt> 
<dd>This function adds a single vertex to the world object (vertices are stored in a large shared list so that common vertices are folded into one). It returns the vertex index of the new vertex. If another vertex with the same position, texture coordinates, normal and colour existed, then this function would return the index of the other vertex, rather than creating a fresh vertex object.</dd> 
<dt>$verticesref = $world-&gt;get_vertices</dt> 
<dd>This returns a reference to the global list of vertices. You <b>must not</b> update or change this list. Use the &quot;add_vertex&quot; method instead.</dd> 
<dt>%layerinfo = $world-&gt;get_layer_info</dt> 
<dd>This method returns a hash. The <i>keys</i> of the hash are layers which contain at least one object. The <i>values</i> of the hash are the number of objects in that layer. <p>For example, if the world contained 3 objects on layer 1, 1 object on layer 2 and 4 objects on layer 5, then the hash returned would be equivalent to:</p>  <pre>  %layerinfo = ( 1 =&gt; 3, 2 =&gt; 1, 5 =&gt; 4 );
    </pre> </dd> 
<dt>@objects = $world-&gt;get_meshes_in_layer ($layer)</dt> 
<dd>Get a list of the objects (i.e. meshes) found in layer $layer. See the DESCRIPTION section above for a description of the mesh structure.</dd>
</dl> <h2>AUTHOR</h2>
<pre>  Richard W.M. Jones, &lt;rich@annexia.org&gt;
</pre> <h2>COPYRIGHT</h2>
<p>XRacer is copyright (C) 1999-2000 Richard W.M. Jones (rich@annexia.org) and other contributors listed in the AUTHORS file.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), <b>xracer</b>(6).</p>
