---
title: "Chemistry::Bond(3)"
name: "chemistry-bond"
section: "3"
letter: "c"
url: "/docs/linux/man/3-chemistry-bond/"
description: "Chemistry::Bond – Chemical bonds as objects in molecules"
---

<p>Chemistry::Bond – Chemical bonds as objects in molecules</p> <h2>SYNOPSIS</h2>
<pre><code>    use Chemistry::Bond;
    # assuming we have molecule $mol with atoms $a1 and $a2
    $bond = Chemistry::Bond-&gt;new(
        id =&gt; "b1", 
        type =&gt; '=', 
        atoms =&gt; [$a1, $a2]
        order =&gt; '2',
    );
    $mol-&gt;add_bond($bond);
    # simpler way of doing the same:
    $mol-&gt;new_bond(
        id =&gt; "b1", 
        type =&gt; '=', 
        atoms =&gt; [$a1, $a2]
        order =&gt; '2',
    );</code></pre><h2>DESCRIPTION</h2>
<p>This module includes objects to describe chemical bonds. A bond is defined as a list of atoms (typically two), with some associated properties.</p> <h3>Bond Attributes</h3>
<p>In addition to common attributes such as id, name, and type, bonds have the order attribute. The bond order is a number, typically the integer 1, 2, 3, or 4.</p> <h2>METHODS</h2>
<dl> 
<dt>Chemistry::Bond-&gt;new(name =&gt; value, ...)</dt> 
<dd>Create a new Bond object with the specified attributes. Sensible defaults are used when possible.</dd> 
<dt>$bond-&gt;<b>order()</b></dt> 
<dd>Sets or gets the bond order.</dd> 
<dt>$bond-&gt;length</dt> 
<dd>Returns the length of the bond, i.e., the distance between the two atom objects in the bond. Returns zero if the bond does not have exactly two atoms.</dd> 
<dt>$bond-&gt;aromatic($bool)</dt> 
<dd>Set or get whether the bond is considered to be aromatic.</dd> 
<dt>$bond-&gt;print</dt> 
<dd>Convert the bond to a string representation.</dd> 
<dt>$bond-&gt;<b>atoms()</b></dt> 
<dd>If called with no parameters, return a list of atoms in the bond. If called with a list (or a reference to an array) of atom objects, define the atoms in the bond and call $atom-&gt;add_bond for each atom in the list. Note: changing the atoms in a bond may have strange side effects; it is safer to treat bonds as immutable except with respect to properties such as name and type.</dd> 
<dt>$bond-&gt;delete</dt> 
<dd>Calls $mol-&gt;delete_bond($bond) on the bond's parent molecule. Note that a bond should belong to only one molecule or strange things may happen.</dd>
</dl> <h2>SOURCE CODE REPOSITORY</h2>
<p>&lt;https://github.com/perlmol/Chemistry-Mol&gt;</p> <h2>SEE ALSO</h2>
<p>Chemistry::Mol, Chemistry::Atom, Chemistry::Tutorial</p> <h2>AUTHOR</h2>
<p>Ivan Tubert-Brohman &lt;itub@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2005 Ivan Tubert-Brohman. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
