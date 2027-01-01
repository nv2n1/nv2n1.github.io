---

title: "admesh(1)"
name: "admesh"
section: "1"
letter: "a"
url: "/docs/linux/man/1-admesh/"
description: "ADMesh – a program for processing triangulated solid meshes"
---

<p>ADMesh – a program for processing triangulated solid meshes</p> <h2>SYNOPSIS</h2>
<pre><code>admesh [OPTION]... file</code></pre><h2>DESCRIPTION</h2>
<p>ADMesh is a program for processing triangulated solid meshes. Currently, ADMesh only reads the STL file format that is used for rapid prototyping applications, although it can write STL, VRML, OFF, and DXF files.</p>
<p>By default, ADMesh performs all of the mesh checking and repairing options on the input file. This means that is checks exact, nearby, remove-unconnected, fill-holes, normal-directions, and normal-values. The file type (ASCII or binary) is automatically detected. The input file is not modified unless it is specified by the <b>--write</b> option. If the following command line was input:</p>
<p><b>admesh sphere.stl</b></p>
<p>The file sphere.stl would be opened and read, it would be checked and fixed if necessary, and the results of processing would be printed out. The results would not be saved.</p>
<p>The default value for tolerance is the length of the shortest edge of the mesh. The default number of iterations is 2, and the default increment is 0.01% of the diameter of a sphere that encloses the entire mesh.</p>
<p>If any of the options <b>--exact</b>, <b>--nearby</b>, <b>--remove-unconnected</b>, <b>--fill-holes</b>, <b>--normal-directions</b>, <b>--reverse-all</b>, <b>--normal-values</b>, or <b>--no-check</b> are given, then no other checks besides that one will be done unless they are specified or unless they are required by ADMesh before the specified check can be done. For example the following command line:</p>
<p><b>admesh --remove-unconnected sphere.stl</b></p>
<p>would first do an exact check because it is required, and then the unconnected facets would be removed. The results would be printed and no other checks would be done.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--x-rotate</b>=<i>angle</i></dt> 
<dd>Rotate CCW about x-axis by angle degrees</dd> 
<dt><b>--y-rotate</b>=<i>angle</i></dt> 
<dd>Rotate CCW about y-axis by angle degrees</dd> 
<dt><b>--z-rotate</b>=<i>angle</i></dt> 
<dd>Rotate CCW about z-axis by angle degrees</dd> 
<dt><b>--xy-mirror</b></dt> 
<dd>Mirror about the xy plane</dd> 
<dt><b>--yz-mirror</b></dt> 
<dd>Mirror about the yz plane</dd> 
<dt><b>--xz-mirror</b></dt> 
<dd>Mirror about the xz plane</dd> 
<dt><b>--scale</b>=<i>factor</i></dt> 
<dd>Scale the file by factor (multiply by factor)</dd> 
<dt><b>--translate</b>=<i>x</i>,y,z</dt> 
<dd>Translate the file to x, y, and z</dd> 
<dt><b>--merge</b>=<i>name</i></dt> 
<dd>Merge file called name with input file</dd> 
<dt><b>-e</b>, <b>--exact</b></dt> 
<dd>Only check for perfectly matched edges</dd> 
<dt><b>-n</b>, <b>--nearby</b></dt> 
<dd>Find and connect nearby facets. Correct bad facets</dd> 
<dt><b>-t</b>, <b>--tolerance</b>=<i>tol</i></dt> 
<dd>Initial tolerance to use for nearby check = tol</dd> 
<dt><b>-i</b>, <b>--iterations</b>=<i>i</i></dt> 
<dd>Number of iterations for nearby check = i</dd> 
<dt><b>-m</b>, <b>--increment</b>=<i>inc</i></dt> 
<dd>Amount to increment tolerance after iteration=inc</dd>
</dl>
<p><b>-u</b>, <b>--remove-unconnected</b> Remove facets that have 0 neighbors</p>
<dl> 
<dt><b>-f</b>, <b>--fill-holes</b></dt> 
<dd>Add facets to fill holes</dd> 
<dt><b>-d</b>, <b>--normal-directions</b></dt> 
<dd>Check and fix direction of normals(ie cw, ccw)</dd> 
<dt><b>--reverse-all</b></dt> 
<dd>Reverse the directions of all facets and normals</dd> 
<dt><b>-v</b>, <b>--normal-values</b></dt> 
<dd>Check and fix normal values</dd> 
<dt><b>-c</b>, <b>--no-check</b></dt> 
<dd>Don't do any check on input file</dd> 
<dt><b>-b</b>, <b>--write-binary-stl</b>=<i>name</i></dt> 
<dd>Output a binary STL file called name</dd> 
<dt><b>-a</b>, <b>--write-ascii-stl</b>=<i>name</i></dt> 
<dd>Output an ascii STL file called name</dd> 
<dt><b>--write-off</b>=<i>name</i></dt> 
<dd>Output a Geomview OFF format file called name</dd> 
<dt><b>--write-dxf</b>=<i>name</i></dt> 
<dd>Output a DXF format file called name</dd> 
<dt><b>--write-vrml</b>=<i>name</i></dt> 
<dd>Output a VRML format file called name</dd> 
<dt><b>--help</b></dt> 
<dd>Display this help and exit</dd> 
<dt><b>--version</b></dt> 
<dd>Output version information and exit</dd>
</dl>
<p>The functions are executed in the same order as the options shown here. So check here to find what happens if, for example, <b>--translate</b> and <b>--merge</b> options are specified together. The order of the options specified on the command line is not important.</p> <h2>EXAMPLES</h2>
<p>To perform all checks except for nearby, the following command line would be used:</p>
<p><b>admesh --exact --remove-unconnected --fill-holes --normal-directions --normal-values sphere.stl</b></p>
<p>Actually, since the <b>exact</b> check is required by ADMesh before <b>remove-unconnected</b>, and <b>remove-unconnected</b> is required before <b>--fill-holes</b>, the above command line could be shortened as follows with the same results:</p>
<p><b>admesh --fill-holes --normal-directions --normal-values sphere.stl</b></p>
<p>And again the same results could be achieved using the short options:</p>
<p><b>admesh -fudev sphere.stl</b></p>
<p>or</p>
<p><b>admesh -fdv sphere.stl</b></p>
<p>The following command lines do the same thing:</p>
<p><b>admesh sphere.stl</b></p>
<p><b>admesh -fundev sphere.stl</b></p>
<p><b>admesh -f -u -n -d -e -v sphere.stl</b></p>
<p>since the <b>-fundev</b> options are implied by default. To eliminate one of the checks, just remove the letter of the check to eliminate from the &quot;word&quot; fundev.</p> <h2>SEE ALSO</h2>
<p>For more information about the options and output read <b>admesh-doc.txt</b> - it is usually located in /usr/share/doc/admesh-x.xx dir.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 1995, 1996 Anthony D. Martin &lt;amartin@engr.csulb.edu&gt;</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA.</p>
