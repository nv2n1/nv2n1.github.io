---
title: "Chemistry::Ring(3)"
name: "chemistry-ring"
section: "3"
letter: "c"
url: "/docs/linux/man/3-chemistry-ring/"
description: "Chemistry::Ring – Represent a ring as a substructure of a molecule"
---

<p>Chemistry::Ring – Represent a ring as a substructure of a molecule</p> <h2>SYNOPSIS</h2>
<pre><code>    use Chemistry::Ring;
    
    # already have a molecule in $mol...
    # create a ring with the first six atoms in $mol
    my $ring = Chemistry::Ring-&gt;new;
    $ring-&gt;add_atom($_) for $mol-&gt;atoms(1 .. 6);
    # find the centroid
    my $vector = $ring-&gt;centroid;
    # find the plane that fits the ring
    my ($normal, $distance) = $ring-&gt;plane;
    # is the ring aromatic?
    print "is aromatic!\n" if $ring-&gt;is_aromatic;
    # "aromatize" a molecule
    Chemistry::Ring::aromatize_mol($mol);
    # get the rings involving an atom (after aromatizing)
    my $rings = $mol-&gt;atoms(3)-&gt;attr('ring/rings');</code></pre><h2>DESCRIPTION</h2>
<p>This module provides some basic methods for representing a ring. A ring is a subclass of molecule, because it has atoms and bonds. Besides that, it has some useful geometric methods for finding the centroid and the ring plane, and methods for aromaticity detection.</p>
<p>This module does not detect the rings by itself; for that, look at Chemistry::Ring::Find.</p>
<p>This module is part of the PerlMol project, &lt;http://www.perlmol.org/&gt;.</p> <h2>METHODS</h2>
<dl> 
<dt>Chemistry::Ring-&gt;new(name =&gt; value, ...)</dt> 
<dd>Create a new Ring object with the specified attributes. Same as &quot;Chemistry::Mol-&gt;new&quot;.</dd> 
<dt>$ring-&gt;centroid</dt> 
<dd>Returns a vector with the centroid, defined as the average of the coordinates of all the atoms in the ring. The vecotr is a Math::VectorReal object.</dd> 
<dt>my ($norm, $d) = $ring-&gt;plane</dt> 
<dd>Returns the normal and distance to the origin that define the plane that best fits the atoms in the ring, by using multivariate regression. The normal vector is a Math::VectorReal object.</dd> 
<dt>$ring-&gt;is_aromatic</dt> 
<dd>Naively guess whether ring is aromatic from the molecular graph, with a method based on Huckel's rule. This method is not very accurate, but works for simple molecules. Returns true or false.</dd>
</dl> <h2>EXPORTABLE SUBROUTINES</h2>
<p>Nothing is exported by default, but you can export these subroutines explicitly, or all of them by using the ':all' tag.</p>
<dl> 
<dt>aromatize_mol($mol)</dt> 
<dd>Finds all the aromatic rings in the molecule and marks all the atoms and bonds in those rings as aromatic. <p>It also adds the 'ring/rings' attribute to the molecule and to all ring atoms and bonds; this attribute is an array reference containing the list of rings that involve that atom or bond (or all the rings in the case of the molecule). NOTE (the ring/rings attribute is experimental and might change in future versions).</p> </dd>
</dl> <h2>SOURCE CODE REPOSITORY</h2>
<p>&lt;https://github.com/perlmol/Chemistry-Ring&gt;</p> <h2>SEE ALSO</h2>
<p>Chemistry::Mol, Chemistry::Atom, Chemistry::Ring::Find, Math::VectorReal.</p> <h2>AUTHOR</h2>
<p>Ivan Tubert-Brohman &lt;itub@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2009 Ivan Tubert-Brohman. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
