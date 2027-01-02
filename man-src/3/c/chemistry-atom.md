---
title: "Chemistry::Atom(3)"
name: "chemistry-atom"
section: "3"
letter: "c"
url: "/docs/linux/man/3-chemistry-atom/"
description: "Chemistry::Atom – Chemical atoms as objects in molecules"
---

<p>Chemistry::Atom – Chemical atoms as objects in molecules</p> <h2>SYNOPSIS</h2>
<pre><code>    use Chemistry::Atom;
    my $atom = new Chemistry::Atom(
        id =&gt; 'a1',
        coords =&gt; [$x, $y, $z],
        symbol =&gt; 'Br'
    );
    print $atom-&gt;print;</code></pre><h2>DESCRIPTION</h2>
<p>This module includes objects to describe chemical atoms. An atom is defined by its symbol and its coordinates, among other attributes. Atomic coordinates are described by a Math::VectorReal object, so that they can be easily used in vector operations.</p> <h3>Atom Attributes</h3>
<p>In addition to common attributes such as id, name, and type, atoms have the following attributes, which are accessed or modified through methods defined below: bonds, coords, internal_coords, Z, symbol, etc.</p>
<p>In general, to get the value of a property, use $atom-&gt;method without any parameters. To set the value, use $atom-&gt;method($new_value). When setting an attribute, the accessor returns the atom object, so that accessors can be chained:</p>

<pre>    $atom-&gt;symbol(&quot;C&quot;)-&gt;name(&quot;CA&quot;)-&gt;coords(1,2,3);
</pre> <h2>METHODS</h2>
<dl> 
<dt>Chemistry::Atom-&gt;new(name =&gt; value, ...)</dt> 
<dd>Create a new Atom object with the specified attributes.</dd> 
<dt>$atom-&gt;Z($new_Z)</dt> 
<dd>Sets and returns the atomic number (Z). If the symbol of the atom doesn't correspond to a known element, Z = undef.</dd> 
<dt>$atom-&gt;symbol($new_symbol)</dt> 
<dd>Sets and returns the atomic symbol.</dd> 
<dt>$atom-&gt;mass($new_mass)</dt> 
<dd>Sets and returns the atomic mass in atomic mass units. Any arbitrary mass may be set explicitly by using this method. However, if no mass is set explicitly and this method is called as an accessor, the return value is the following: <p>1) If the mass number is undefined (see the mass_number method below), the relative atomic mass from the 1995 IUPAC recommendation is used. (Table stolen from the Chemistry::MolecularMass module by Maksim A. Khrapov).</p> <p>2) If the mass number is defined and the Chemistry::Isotope module is available and it knows the mass for the isotope, the exact mass of the isotope is used; otherwise, the mass number is returned.</p> </dd> 
<dt>$atom-&gt;mass_number($new_mass_number)</dt> 
<dd>Sets or gets the mass number. The mass number is undefined unless is set explicitly (this module does not try to guess a default mass number based on the natural occurring isotope distribution).</dd> 
<dt>$atom-&gt;coords</dt> 
<dd> <pre>    my $vector = $atom-&gt;coords;  # get a Math::VectorReal object
    $atom-&gt;coords($vector);      # set a Math::VectorReal object 
    $atom-&gt;coords([$x, $y, $z]); # also accepts array refs 
    $atom-&gt;coords($x, $y, $z);   # also accepts lists
    </pre> <p>Sets or gets the atom's coordinates. It can take as a parameter a Math::VectorReal object, a reference to an array, or the list of coordinates.</p> </dd> 
<dt>$atom-&gt;internal_coords</dt> 
<dd> <pre>    # get a Chemistry::InternalCoords object
    my $ic = $atom-&gt;internal_coords;      
    # set a Chemistry::InternalCoords object 
    $atom-&gt;internal_coords($vic);         
    # also accepts array refs 
    $atom-&gt;internal_coords([8, 1.54, 7, 109.47, 6, 120.0]);   
    # also accepts lists
    $atom-&gt;internal_coords(8, 1.54, 7, 109.47, 6, 120.0);
    </pre> <p>Sets or gets the atom's internal coordinates. It can take as a parameter a Chemistry::InternalCoords object, a reference to an array, or the list of coordinates. In the last two cases, the list elements are the following: atom number or reference for distance, distance, atom number or reference for angle, angle in degrees, atom number or reference for dihedral, dihedral in degrees.</p> </dd> 
<dt>$atom-&gt;x3, $atom-&gt;y3, $atom-&gt;z3</dt> 
<dd>Get the x, y or z 3D coordinate of the atom. This methods are just accessors that don't change the coordinates. $atom-&gt;x3 is short for ($atom-&gt;coords-&gt;array)[0], and so on.</dd> 
<dt>$atom-&gt;formal_charge($charge)</dt> 
<dd>Set or get the formal charge of the atom.</dd> 
<dt>$atom-&gt;formal_radical($radical)</dt> 
<dd>Set or get the formal radical multiplicity for the atom.</dd> 
<dt>$atom-&gt;implicit_hydrogens($h_count)</dt> 
<dd>Set or get the number of implicit hydrogen atoms bonded to the atom.</dd> 
<dt>$atom-&gt;hydrogens($h_count)</dt> 
<dd>Set or get the number of implicit hydrogen atoms bonded to the atom (DEPRECATED: USE &quot;implicit_hydrogens&quot; INSTEAD).</dd> 
<dt>$atom-&gt;total_hydrogens($h_count)</dt> 
<dd>Get the total number of hydrogen atoms bonded to the atom (implicit + explicit).</dd> 
<dt>$atom-&gt;sprout_hydrogens</dt> 
<dd>Convert all the implicit hydrogens for this atom to explicit hydrogens. Note: it does <b>not</b> generate coordinates for the new atoms.</dd> 
<dt>$atom-&gt;collapse_hydrogens</dt> 
<dd>Delete neighboring hydrogen atoms and add them as implicit hydrogens for this atom.</dd> 
<dt>$atom-&gt;calc_implicit_hydrogens</dt> 
<dd>Use heuristics to figure out how many implicit hydrogens should the atom have to satisfy its normal &quot;organic&quot; valence. Returns the number of hydrogens but does not affect the atom object.</dd> 
<dt>$atom-&gt;add_implicit_hydrogens</dt> 
<dd>Similar to calc_implicit_hydrogens, but it also sets the number of implicit hydrogens in the atom to the new calculated value. Equivalent to  <pre>    $atom-&gt;implicit_hydrogens($atom-&gt;calc_implicit_hydrogens);
    </pre> <p>It returns the atom object.</p> </dd> 
<dt>$atom-&gt;aromatic($bool)</dt> 
<dd>Set or get whether the atom is considered to be aromatic. This property may be set arbitrarily, it doesn't imply any kind of &quot;intelligent aromaticity detection&quot;! (For that, look at the Chemistry::Ring module).</dd> 
<dt>$atom-&gt;valence</dt> 
<dd>Returns the sum of the bond orders of the bonds in which the atom participates, including implicit hydrogens (which are assumed to have bond orders of one).</dd> 
<dt>$atom-&gt;explicit_valence</dt> 
<dd>Like &quot;valence&quot;, but excluding implicit hydrogen atoms. To get the raw number of bonds, without counting bond orders, call $atom-&gt;bonds in scalar context.</dd> 
<dt>$atom-&gt;delete</dt> 
<dd>Calls $mol-&gt;delete_atom($atom) on the atom's parent molecule.</dd> 
<dt>$atom-&gt;parent</dt> 
<dd>Returns the atom's containing object (the molecule to which the atom belongs). An atom can only have one parent.</dd> 
<dt>$atom-&gt;neighbors($from)</dt> 
<dd>Return a list of neighbors. If an atom object $from is specified, it will be excluded from the list (this is useful if an atom wants to know who its neighbor's neighbors are, without counting itself).</dd> 
<dt>$atom-&gt;bonds($from)</dt> 
<dd>Return a list of bonds. If an atom object $from is specified, bonds to that atom will be excluded from the list.</dd> 
<dt>$atom-&gt;bonds_neighbors($from)</dt> 
<dd>Return a list of hash references, representing the bonds and neighbors from the atom. If an atom object $from is specified, it will be excluded from the list. The elements of the hash are 'to', and atom reference, and 'bond', a bond reference. For example,  <pre>    for my $bn ($atom-&gt;bonds_neighbors) {
        print &quot;bond $bn-&gt;{bond} point to atom $bn-&gt;{to}\n&quot;;
    }
    </pre> </dd> 
<dt>($distance, $closest_atom) = $atom-&gt;distance($obj)</dt> 
<dd>Returns the minimum distance to $obj, which can be an atom, a molecule, or a vector. In scalar context it returns only the distance; in list context it also returns the closest atom found. It can also be called as a function, Chemistry::Atom::distance (which can be exported).</dd> 
<dt>$atom-&gt;angle($atom2, $atom3)</dt> 
<dd>Returns the angle in radians between the atoms involved. $atom2 is the atom in the middle. Can also be called as Chemistry::Atom::angle($atom1, $atom2, $atom3). This function can be exported. Note: if you override this method, you may also need to override angle_deg or strange things may happen.</dd> 
<dt>$atom-&gt;angle_deg($atom2, $atom3)</dt> 
<dd>Same as <b>angle()</b>, but returns the value in degrees. May be exported.</dd> 
<dt>$atom-&gt;dihedral($atom2, $atom3, $atom4)</dt> 
<dd>Returns the dihedral angle in radians between the atoms involved. Can also be called as Chemistry::Atom::dihedral($atom1, $atom2, $atom3, $atom4). May be exported. Note: if you override this method, you may also need to override dihedral_deg and angle or strange things may happen.</dd> 
<dt>$atom-&gt;dihedral_deg($atom2, $atom3, $atom4)</dt> 
<dd>Same as <b>dihedral()</b>, but returns the value in degrees. May be exported.</dd> 
<dt>$atom-&gt;print</dt> 
<dd>Convert the atom to a string representation (used for debugging).</dd> 
<dt>my $info = $atom-&gt;sprintf($format)</dt> 
<dd>Format interesting atomic information in a concise way, as specified by a printf-like format.  <pre>    %s - symbol
    %Z - atomic number
    %n - name
    %q - formal charge
    %h - implicit hydrogen count
    %v - valence
    %i - id
    %8.3m - mass, formatted as %8.3f with core sprintf
    %8.3x - x coordinate, formatted as %8.3f with core sprintf
    %8.3y - y coordinate, formatted as %8.3f with core sprintf
    %8.3z - z coordinate, formatted as %8.3f with core sprintf
    %% - %
    </pre> </dd> 
<dt>$atom-&gt;printf($format)</dt> 
<dd>Same as $atom-&gt;sprintf, but prints to standard output automatically. Used for quick and dirty atomic information dumping.</dd>
</dl> <h2>SOURCE CODE REPOSITORY</h2>
<p>&lt;https://github.com/perlmol/Chemistry-Mol&gt;</p> <h2>SEE ALSO</h2>
<p>Chemistry::Mol, Chemistry::Bond, Math::VectorReal, Chemistry::Tutorial, Chemistry::InternalCoords</p> <h2>AUTHOR</h2>
<p>Ivan Tubert-Brohman &lt;itub@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2005 Ivan Tubert-Brohman. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
