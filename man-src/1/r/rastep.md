---
title: "rastep(1)"
name: "rastep"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rastep/"
description: "rastep – (Raster3D Thermal Ellipsoid Program)"
---

<p>rastep – (Raster3D Thermal Ellipsoid Program)</p> <h2>SYNOPSIS</h2>
<p>rastep [-h] [-iso] [-Bcolor Bmin Bmax] [-prob Plevel] [-fancy[0-3]] [-radius R] &lt; infile.pdb &gt; ellipsoids.r3d</p><p>rastep -tabulate [tabfile] [-by_atomtype] [-com [comtabfile]] &lt; infile.pdb &gt; statistics.text</p><p>Rastep reads a PDB coordinate file. This file must contain ANISOU records describing atoms refined anisotropically. Rastep can either create an input file for the Raster3D render program or perform a statistical analysis of the atomic anisotropy for various classes of input atoms. By default the program creates an ellipsoid+stick scene description in which each atom is represented by an ellipsoid enclosing an isosurface of the probability density function. These are commonly known as thermal ellipsoids.</p><p>The program can be run in an alternate mode, controlled by the -tabulate option, in which the primary output to stdout is a list of the Eigenvalues of the Uij matrix, followed by the corresponding atomic anisotropy and isotropic Ueq, for each atom in the input file with both an ATOM record and a matching ANISOU record. This mode is used by the validation tools Parvati and Skittls.</p><h2>EXAMPLES</h2>
<p>To describe thermal ellipsoids at the 50% probability level, with default CPK colors, and send it for immediate rendering into a PNG file</p>
<p> <br/> rastep &lt; infile.pdb | render -png picture.png</p>
<p>To describe the same ellipsoids colored by Biso, omitting header records so that the resulting input file can be merged with other scene components</p>
<p> <br/> rastep -h -Bcolor 10. 30. &lt; infile.pdb &gt; ellipsoids.r3d <br/> cat header.r3d ellipsoids.r3d otherstuff.r3d | render &gt; picture.png</p> <h2>OPTIONS</h2>
<p><b>-auto</b></p>
<p>Auto-selection of viewing angle, chosen to minimize the spread of the atoms along the view direction.</p>
<p><b>-Bcolor Bmin Bmax</b></p>
<p>Assign colors based on B values rather than mathcing ATOM records against input or default COLOUR records. Atoms with B &lt;= Bmin will be colored dark blue; atoms with B &gt;= Bmax will be colored light red; atoms with Bmin &lt; B &lt; Bmax will be assigned colors shading smoothly through the spectrum from blue to red.</p>
<p><b>-fancy[0-6]</b></p>
<p>The <i>-fancy</i> option selects increasingly complex representations of the rendered ellipsoids. <br/> -fancy0 [default] = solid surface <br/> -fancy1 = principal axes of ellipsoid, with transparent bounding surface <br/> -fancy2 = colored equatorial planes of the ellipsoid <br/> -fancy3 = colored equatorial planes with transparent bounding surface <br/> -fancy4 = transparent bounding surface containing longest principle axis <br/> -fancy5 = for ORTEP lovers, a solid ellipsoid with one octant missing <br/> -fancy6 = for ORTEP lovers who want the missing octant in a separate color</p>
<p><b>-h</b></p>
<p>Suppress header records in output. By default <i>rastep</i> will produce an output file which starts with header records containing a default set of scaling and processing options. The <i>-h</i> flag will suppress these header records. This option is useful for producing files which describe only part of a scene, and which are to be later combined with descriptor files produced by other programs.</p>
<p><b>-iso</b></p>
<p>Force isotropic probability surfaces (spheres). By default rastep will look for ANISOU records in the PDB file and use these to generate ellipsoids. If no ANISOU record is present for a given atom, the B value given in the ATOM/HETATM record will be used to generate a sphere instead. Selecting the <i>-iso</i> option will force the program to use the B value in the ATOM record even if an ANISOU record is also present.</p>
<p><b>-mini</b></p>
<p>Auto-orientation (as in -auto) and small size plot (176x208).</p>
<p><b>-nohydrogens</b></p>
<p>Do not plot hydrogens, even if present in PDB file.</p>
<p><b>-prob Plevel</b></p>
<p>By default, isosurfaces are drawn to enclose the 50% probability level in the density function described by the Uij values in the ANISOU record. The <i>-prob</i> option allows you to select a different probability level instead. If 0 &lt; Plevel &lt; 1 this value is interpreted as a fraction; if Plevel &gt; 1 this value is interpreted as a percent.</p>
<p><b>-radius R</b></p>
<p>By default, rastep draws bonds with radius 0.10A between neighboring atoms using the same algorithm as rods. This option allows you to change the radius of the bonds. If the radius is set to 0 no bonds are drawn.</p>
<p><b>-tabulate [tabfile]</b></p>
<p>The -tabulate option requests that the program accumulate and print statistics on the distribution of anisotropy among atoms in the input file rather than producing an input file for render. The principle axes and anisotropy of each atom are written to stdout. An overall statistical summary is written to tabfile if specified, otherwise to stdout.</p>
<p><b>-by_atomtype</b></p>
<p>The -by_atomtype option is a modifier to -tabulate. It causes a further subdivision of atoms by atom type in the preparation of statistical summaries. Atom types are taken from columns 77:78 of the PDB ATOM records.</p>
<p><b>-com [comtabfile]</b></p>
<p>Tabulate distribution of anisotropy in shells by distance from center-of-mass. Output to comtabfile if specified, otherwise to stdout.</p>
 <h2>NOTES</h2>
<p>There is little, if any, consistency in format among the various programs which write out anisotropic displacement parameters. This program interprets the Uij values in the order specified for ANISOU records in PDB format. That is, columns 29-70 of the PDB record are interpreted as integers representing 10000 * Uij, in the order U11 U22 U33 U12 U13 U23. Note in particular that the order of the cross-terms is not the same as that used by ORTEP or shelx, neither of which use PDB format anyway. However, the program shelxpro will produce correctly formatted PDB records from a shelx coordinate file.</p>

 <h2>SOURCE</h2>
<p><b>web URL:</b> <br/> http://www.bmsc.washington.edu/raster3d/raster3d.html <b>contact:		</b> <br/> Ethan A Merritt <br/> University of Washington, Seattle WA 98195 <br/> merritt@u.washington.edu</p>
 <h2>SEE ALSO</h2>
<p>raster3d(l), render(l)</p> <h2>AUTHORS</h2>
<p>	Ethan A Merritt.</p>
