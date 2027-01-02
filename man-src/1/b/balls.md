---
title: "balls(1)"
name: "balls"
section: "1"
letter: "b"
url: "/docs/linux/man/1-balls/"
description: "balls – preprocessor for space-filling models in Raster3D molecular graphics package"
---

<p>balls – preprocessor for space-filling models in Raster3D molecular graphics package</p> <h2>SYNOPSIS</h2>
<p>balls [-h]</p><p>Balls reads a file describing atom colours and/or a PDB coordinate file and produces a file containing Raster3D descriptor records for each atom in the input file. The file produced by balls may be fed directly to render or it may be combined with descriptor files produced by other Raster3D utilities.</p><h2>EXAMPLES</h2>
<p>To describe a simple space-filling model coloured by residue type:</p>
<p> <br/> cat mycolours.pdb protein.pdb | balls | render &gt; mypicture.png</p>
<p>To include a pre-selected view matrix with the same model:</p>
<p> <br/> cp view1.matrix setup.matrix <br/> cat mycolours.pdb protein.pdb | balls | render &gt; mypicture.png</p>
<p>To prepend header records describing a pre-selected scale and view:</p>
<p> <br/> cat mycolours.pdb protein.pdb | balls -h &gt; balls.r3d <br/> cat header.r3d balls.r3d | render &gt; mypicture.png</p> <h2>OPTIONS</h2>
<p><b>-h</b></p>
<p>Suppress header records in output. By default <i>balls</i> will produce an output file which starts with header records containing a default set of scaling and processing options. The <i>-h</i> flag will suppress these header records so that the output file contains only sphere descriptors. This option is useful for producing files which describe only part of a scene, and which are to be later combined with descriptor files produced by other programs.</p>
 <h2>DESCRIPTION</h2>
<p>The input to <i>balls</i> consists of a single text file containing colour information and atomic coordinates in PDB data bank format. Coordinates are output as Raster3D descriptor records with colours and sphere radii assigned according to the COLO records described below. By default atoms are assigned CPK colours. By default the output file contains a set of header records as required by the <i>render</i> program. The header is constructed to include a TMAT matrix corresponding to the transformation matrix contained in file <i>setup.matrix</i> (if it exists), or to the Eulerian angles contained in file <i>setup.angles</i> (if it exists).</p>

<p>Colours are assigned to atoms using a matching process, using COLOUR records prepended to the input PDB file. Raster3D uses a pseudo-PDB record type with with COLO in the first 4 columns:</p>
<p> <br/> Columns</p>
<p> <br/> 1 - 4 COLO</p>
<p> <br/> 7 - 30 Mask (described below)</p>
<p> <br/> 31 - 38 Red component</p>
<p> <br/> 39 - 46 Green component</p>
<p> <br/> 47 - 54 Blue component</p>
<p> <br/> 55 - 60 van der Waals radius in Angstroms</p>
<p> <br/> 61 - 80 Comments</p>
<p>Note that the Red, Green, and Blue components are in the same positions as the X, Y, and Z components of an ATOM or HETA record, and the van der Waals radius goes in place of the Occupancy. The Red, Green, and Blue components must all be in the range 0 to 1.</p>
<p>The Mask field is used in the matching process as follows. First the program reads in and stores all the ATOM, HETA, and COLOUR records in input order. Then it goes through each stored ATOM/HETA record in turn, and searches for a COLOUR record that matches the ATOM/HETA record in all of columns 7 through 30. The first such COLOUR record to be found determines the colour and radius of the atom.</p>
<p>In order that one COLOUR record can provide colour and radius specifications for more than one atom (e.g., based on residue or atom type, or any other criterion for which labels can be given somewhere in columns 7 through 30), the &quot;#&quot; symbol is used as a wildcard. I.e. a # in a COLOUR record matches any character in the corresponding column in an ATOM or HETA record. All other characters must match literally to count as a match. Note that the very last COLO record in the input should have # symbols in all of columns 7 through 30 in order to provide a colour for any atom whose ATOM/HETA record fails to match any previous COLOUR record. This idea of matching masks for colour specifications is due to Colin Broughton.</p>
<p>Several files of COLOUR records, including one based on Bob Fletterick's &quot;Shapely Models&quot; and another mimicking CPK model parts, are provided as samples.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt>The files setup.matrix and setup.angles, if they exist, affect the</dt> 
<dd>header records produced by <i>balls</i>.  </dd>
</dl> <h2>SOURCE</h2>
<p><b>anonymous ftp site:	</b> <br/> ftp.bmsc.washington.edu</p>
<p><b>web URL:</b> <br/> http://www.bmsc.washington.edu/raster3d/raster3d.html</p>
<p><b>contact:		</b> <br/> Ethan A Merritt <br/> University of Washington, Seattle WA 98195 <br/> merritt@u.washington.edu</p>
 <h2>SEE ALSO</h2>
<p>render(l), rods(l), ribbon(l)</p> <h2>AUTHORS</h2>
<p>Originally written by David J Bacon and Wayne F Anderson. <br/> Extensions and revisions by Ethan A Merritt.</p>
