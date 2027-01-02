---
title: "voronota(1)"
name: "voronota"
section: "1"
letter: "v"
url: "/docs/linux/man/1-voronota/"
description: "Voronota – software for Voronoi tessellation-based analysis of macromolecular structures"
---

<p>Voronota – software for Voronoi tessellation-based analysis of macromolecular structures</p> <h2>SYNOPSIS</h2>
<p>voronota command [options]...</p><p>voronota-voromqa [options]...</p><p>voronota-cadscore [options]...</p><p>voronota-contacts [options]...</p><p>voronota-volumes [options]...</p><p>voronota-pocket [options]...</p><p>voronota-membrane [options]...</p><h2>DESCRIPTION</h2>
<p>The analysis of macromolecular structures often requires a comprehensive definition of atomic neighborhoods. Such a definition can be based on the Voronoi diagram of balls, where each ball represents an atom of some van der Waals radius. Voronota is a software tool for finding all the vertices of the Voronoi diagram of balls. Such vertices correspond to the centers of the empty tangent spheres defined by quadruples of balls. Voronota is especially suitable for processing three-dimensional structures of biological macromolecules such as proteins and RNA.</p>
<p>Since version 1.2 Voronota also uses the Voronoi vertices to construct inter-atom contact surfaces and solvent accessible surfaces. Voronota provides tools to query contacts, generate contacts graphics, compare contacts and evaluate quality of protein structural models using contacts.</p>
<p>The list of all available Voronota commands is displayed when executing Voronota without any parameters.</p>
<p>Command help is shown when --help command line option is present, for example:</p>
<dl> 
 
<dd> <pre>voronota calculate-vertices --help
    </pre> </dd>
</dl>
<p>Using --help option without specific command results in printing help for all commands:</p>
<dl> 
 
<dd> <pre>voronota --help
    </pre> </dd>
</dl>
<p>There are several Voronota wrapper scripts, their interfaces can displayed similarly:</p>
<dl> 
 
<dd> <pre>voronota-voromqa --help
voronota-cadscore --help
voronota-contacts --help
voronota-volumes --help
voronota-pocket --help
voronota-membrane --help
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p>The <i>README</i> file distributed with Voronota contains more detailed documentation.</p>
<p>The Voronota source code and all the supporting files may be downloaded from &lt;https://github.com/kliment-olechnovic/voronota/releases&gt;.</p> <h2>AUTHORS</h2>
<p>Kliment Olechnovic.</p>
