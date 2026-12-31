---

title: "meshlab(1)"
name: "meshlab"
section: "1"
letter: "m"
url: "/docs/linux/man/1-meshlab/"
description: "meshlab – The open source mesh processing system."
---

<p><code>meshlab</code> – The open source mesh processing system.</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>meshlab</code></td> <td>[<code>-h</code> | <code>--help</code>]</td> </tr>
</table><table> <tr> <td><code>meshlab</code></td> <td>[<var>file ...</var>] [<var>viewxmlfile</var>]</td> </tr>
</table><table> <tr> <td><code>meshlab</code></td> <td>[<var>projectfile</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>meshlab</code> is an interactive tool for manipulating meshes.</p>
<p>The arguments are as follows:</p>
<dl> 
<dt><code>-h</code> | <code>--help</code></dt> 
<dd>Show a brief help.</dd> 
<dt><var>file ...</var></dt> 
<dd>Mesh/model file(s) to load.</dd> 
<dt><var>viewxmlfile</var></dt> 
<dd>An XML file specifying the camera view</dd> 
<dt><var>projectfile</var></dt> 
<dd>An .mlp MeshLab project file to load.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The <code>meshlab</code> utility exits 0 on success, and &gt;0 if an error occurs.</p> <h2>EXAMPLES</h2>
<p>Run MeshLab opening the files mesh1.obj and mesh2.obj with camera view set in view.xml :</p>
<p><code>$ meshlab mesh1.obj mesh2.obj view.xml</code></p>
<p>Run MeshLab opening the MeshLab project project.mlp :</p>
<p><code>$ meshlab project.mlp</code></p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-meshlabserver/">meshlabserver</a>(1) Paolo Cignoni, Visual Computing Lab - ISTI - CNR</p>
