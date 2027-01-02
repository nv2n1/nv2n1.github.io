---
title: "Chemistry::Tutorial(3)"
name: "chemistry-tutorial"
section: "3"
letter: "c"
url: "/docs/linux/man/3-chemistry-tutorial/"
description: "Chemistry::Tutorial – PerlMol Quick Tutorial"
---

<p>Chemistry::Tutorial – PerlMol Quick Tutorial</p> <h2>Introduction</h2>
<p>The modules in the PerlMol toolkit are designed to simplify the handling of molecules from Perl programs in a general and extensible way. These modules are object-oriented; however, this tries to assume little or no knowledge of object-oriented programming in Perl. For a general introduction about how to use object-oriented modules, see HTML::Tree::AboutObjects.</p>
<p>This document shows some of the more common methods included in the PerlMol toolkit, in a reasonable order for a quick introduction. For more details see the perldoc pages for each module.</p> <h2>How to read a molecule from a file</h2>
<p>The following code will read a PDB file:</p>

<pre>    use Chemistry::Mol;
    use Chemistry::File::PDB;
    my $mol = Chemistry::Mol-&gt;read(&quot;test.pdb&quot;);
</pre>
<p>The first two lines (which only need to be used once in a given program) tell Perl that you want to &quot;use&quot; the specified modules The third line reads the file and returns a molecule object.</p>
<p>To read other formats such as MDL molfiles, you need to &quot;use&quot; the corresponding module, such as Chemistry::File::MDLMol. Readers for several formats are under development.</p> <h2>The molecule object</h2>
<p>&quot;Chemistry::Mol-&gt;read&quot; returns a Chemistry::Mol object. An <i>object</i> is a data structure of a given <i>class</i> that has <i>methods</i> (i.e. subroutines) associated with it. To access or modify an object's properties, you call the methods on the object through &quot;arrow syntax&quot;:</p>

<pre>    my $name = $mol-&gt;name; # return the name of the molecule
    $mol-&gt;name(&quot;water&quot;);   # set the name of the molecule to &quot;water&quot;
</pre>
<p>Note that these so-called accessor methods return the molecule object when they are used to set a property. A consequence of that if you want, you can &quot;chain&quot; several methods to set several options in one line:</p>

<pre>    $mol-&gt;name(&quot;water&quot;)-&gt;type(&quot;wet&quot;);
</pre>
<p>A Chemistry::Mol object contains essentially a list of atoms, a list of bonds, and a few generic properties such as name, type, and id. The atoms and bonds themselves are also objects.</p> <h2>Writing a molecule file</h2>
<p>To write a molecule to a file, just use the &quot;write&quot; method:</p>

<pre>    $mol-&gt;write(&quot;test.pdb&quot;);
</pre>
<p>Make sure you &quot;use&quot;d the right file I/O module. If you want to load all the available file I/O modules, you can do it with</p>

<pre>    use Chemistry::File ':auto';
</pre> <h2>Selecting atoms in a molecule</h2>
<p>You can get an array of all the atoms by calling the atoms method without parameters, or a specific atom by giving its index:</p>

<pre>    @all_atoms = $mol-&gt;atoms;
    $atom3 = $mol-&gt;atoms(3);
</pre>
<p><b>Note</b>: Atom and bond indices are counted from 1, not from 0. This deviation from common Perl usage was made to be consistent with the way atoms are numbered in most common file formats.</p>
<p>You can select atoms that match an arbitrary expression by using Perl's built-in &quot;grep&quot; function:</p>

<pre>    # get all oxygen atoms within 3.0 Angstroms of atom 37
    @close_oxygens = grep {
        $_-&gt;symbol eq 'O' 
        and $_-&gt;distance($mol-&gt;atoms(37)) &lt; 3.0 
    } $mol-&gt;atoms;
</pre>
<p>The &quot;grep&quot; function loops through all the atoms returned by &quot;$mol-&gt;atoms&quot;, aliasing each to $_ at each iteration, and returns only those for which the expression in braces is true.</p>
<p>Using &quot;grep&quot; is a general way of finding atoms; however, since finding atoms by name is common, a convenience method is available for that purpose.</p>

<pre>    $HB1     = $mol-&gt;atoms_by_name('HB1');
    @H_atoms = $mol-&gt;atoms_by_name('H.*'); # name treated as a regex
</pre>
<p>Since the atom name is not generally unique, even the first example above might match more than one atom. In that case, only the first one found is returned. In the second case, since you are assigning to an array, all matching atoms are returned.</p> <h2>The atom object</h2>
<p>Atoms are usually the most interesting objects in a molecule. Some of their main properties are Z, symbol, and coords.</p>

<pre>    $atom-&gt;Z(8); # set atomic number to 8
    $symbol = $atom-&gt;symbol;
    $coords = $atom-&gt;coords;
</pre> <h3>Atom coordinates</h3>
<p>The coordinates returned by &quot;$atom-&gt;coords&quot; are a Math::VectorReal object. You can print these objects and use them to do vector algebra:</p>

<pre>    $c1            = $atom1-&gt;coords;
    $c2            = $atom2-&gt;coords;
    $dot_product   = $c1 . $c2;       # returns a scalar
    $cross_product = $c1 x $c2;       # returns a vector
    $delta         = $c2 - $c1;       # returns a vector
    $distance      = $delta-&gt;length;  # returns a scalar
    ($x, $y, $z)   = $c1-&gt;array;      # get the components of $c1
    print $c1;     # prints something like &quot;[ 1.0E0  2.0E0  3.0E0 ]&quot;
</pre>
<p>Since one is very often interested in calculating the distance between atoms, Atom objects provide a &quot;distance&quot; method to save some typing:</p>

<pre>    $d  = $atom1-&gt;distance($atom2);
    $d2 = $atom1-&gt;distance($molecule2);
</pre>
<p>In the second case, the value obtained is the minimum distance between the atom and the molecule. This can be useful for things such as finding the water molecules closest to a given atom.</p>
<p>Atoms may also have internal coordinates, which define the position of an atom relative to the positions of other atoms by means of a distance, an angle, and a dihedral angle. Those coordinates can be accessed through the $atom-&gt;internal_coords method, which uses Chemistry::InternalCoords objects.</p> <h2>The Bond object</h2>
<p>A Chemistry::Bond object is a list of atoms with an associated bond order. In most cases, a bond has exactly two atoms, but we don't want to exclude possibilities such as three-center bonds. You can get the list of atoms in a bond by using the &quot;atoms&quot; method; the bond order is accessed trough the &quot;order&quot; method;</p>

<pre>    @atoms_in_bond = $bond-&gt;atoms;
    $bond_order    = $bond-&gt;order;
</pre>
<p>The other interesting method for Bond objects is &quot;length&quot;, which returns the distance between the two atoms in a bond (this method requires that the bond have two atoms).</p>

<pre>    my $bondlength = $bond-&gt;length;
</pre>
<p>In addition to these properties, Bond objects have the generic properties described below. The most important of these, as far as bonds are concerned, is &quot;type&quot;.</p> <h2>Generic properties</h2>
<p>There are three generic properties that all PerlMol objects have:</p>
<dl> 
<dt>id</dt> 
<dd>Each object must have a unique ID. In most cases you don't have to worry about it, because it is assigned automatically unless you specify it. You can use the &quot;by_id&quot; method to select an object contained in a molecule:  <pre>    $atom = $mol-&gt;by_id(&quot;a42&quot;);
    </pre> <p>In general, ids are preferable to indices because they don't change if you delete or move atoms or other objects.</p> </dd> 
<dt>name</dt> 
<dd>The name of the object does not have any meaning from the point of view of the core modules, but most file types have the concept of molecule name, and some (such as PDB) have the concept of atom names.</dd> 
<dt>type</dt> 
<dd>Again, the meaning of type is not universally defined, but it would likely be used to specify atom types and bond orders.</dd>
</dl>
<p>Besides these, the user can specify arbitrary attributes, as discussed in the next section.</p> <h2>User-specified attributes</h2>
<p>The core PerlMol classes define very few, very generic properties for atoms and molecules. This was chosen as a &quot;minimum common denominator&quot; because every file format and program has different ideas about the names, values and meaning of these properties. For example, some programs only allow bond orders of 1, 2, and 3; some also have &quot;aromatic&quot; bonds; some use calculated non-integer bond orders. PerlMol tries not to commit to any particular convention, but it allows you to specify whatever attributes you want for any object (be it a molecule, an atom, or a bond). This is done through the &quot;attr&quot; method.</p>

<pre>    $mol-&gt;attr(&quot;melting point&quot;, &quot;273.15&quot;); # set m.p.
    $color = $atom-&gt;attr(&quot;color&quot;); # get atom color
</pre>
<p>The core modules store these values but they don't know what they mean and they don't care about them. Attributes can have whatever name you want, and they can be of any type. However, by convention, non-core modules that need additional attributes should prefix their name with a <i>namespace</i>, followed by a slash. (This is done to avoid modules fighting over the same attribute name.) For example, atoms created by the PDB reader module (Chemistry::File::PDB) have the &quot;pdb/residue&quot; attribute.</p>

<pre>    $mol  = Chemistry::Mol-&gt;read(&quot;test.pdb&quot;);
    $atom = $mol-&gt;atoms(1234);
    print $atom-&gt;attr(&quot;pdb/residue_name&quot;); # prints &quot;ALA123&quot;
</pre> <h2>Molecule subclasses</h2>
<p>You can do lots of interesting thing with plain molecules. However, for some applications you may want to extend the features of the main Chemistry::Mol class. There are several subclasses of Chemistry::Mol available already:</p>
<dl> 
<dt>Chemistry::MacroMol</dt> 
<dd>Used for macromolecules.</dd> 
<dt>Chemistry::Pattern</dt> 
<dd>Used for substructure matching.</dd> 
<dt>Chemistry::Ring</dt> 
<dd>Used for representing rings (cycles) in molecules.</dd> 
<dt>Chemistry::Reaction</dt> 
<dd>Used for representing and applying chemical transformations.</dd>
</dl>
<p>As an example we'll discuss macromolecules. Future versions of this tutorial may also include a discussion about patterns and rings.</p> <h2>Macromolecules</h2>
<p>So far we have assumed that we are dealing with molecules of the Chemistry::Mol class. However, one of the interesting things about object-oriented programming is that classes can be extended. For dealing with macromolecules, we have the MacroMol class, which extends the Chemistry::Mol class. This means that in practice you can use a Chemistry::MacroMol object exactly as you would use a Chemistry::Mol object, but with some added functionality. In fact, the PDB reader can return Chemistry::MacroMol instead of Chemistry::Mol objects just by changing the first example like this:</p>

<pre>    use Chemistry::MacroMol;
    use Chemistry::File::PDB;
    my $macromol = Chemistry::MacroMol-&gt;read(&quot;test.pdb&quot;);
</pre>
<p>Now the question is, what is the &quot;added functionality&quot; that MacroMol objects have on top of the original Chemistry::Mol object?</p> <h3>The MacroMol object</h3>
<p>For the purposes of this module, a macromolecule is considered to be a big molecule where atoms are divided in <i>Domains</i>. A domain is just a subset of the atoms in the molecule; in a protein, a domain would be just a residue.</p>
<p>You can select domains in a molecule in a way similar to that used for atoms and bonds, in this case through the &quot;domains&quot; method:</p>

<pre>    my @all_domains = $macromol-&gt;domains;
    my $domain      = $macromol-&gt;domains(57);
</pre> <h3>The Domain object</h3>
<p>A domain is a substructure of a larger molecule. Other than having a <i>parent</i> molecule, a domain is just like a molecule. In other words, the Domain class extends the Chemistry::Mol class; it is basically a collection of atoms and bonds.</p>

<pre>    my @atoms_in_domain = $domain-&gt;atoms;
    my $atom5_in_domain = $domain-&gt;atoms(5);
</pre>
<p>If you want to get at a given atom in a given domain in a macromolecule, you can &quot;chain&quot; the method calls without having to save the Domain object in a temporary variable:</p>

<pre>    my $domain57_atom5 = $macromol-&gt;domains(57)-&gt;atoms(5);
    my $res233_HA = $macromol-&gt;domains(233)-&gt;atoms_by_name('HA');
</pre>
<p>The second example is a good way of selecting an atom from a PDB file when you know the residue number and atom name.</p> <h2>VERSION</h2>
<p>0.38</p> <h2>SOURCE CODE REPOSITORY</h2>
<p>&lt;https://github.com/perlmol/Chemistry-Mol&gt;</p> <h2>SEE ALSO</h2>
<p>Chemistry::Mol, Chemistry::Atom, Chemistry::Bond, Chemistry::File, Chemistry::MacroMol, Chemistry::Domain.</p> <h2>AUTHOR</h2>
<p>Ivan Tubert-Brohman &lt;itub@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2005 Ivan Tubert-Brohman. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
