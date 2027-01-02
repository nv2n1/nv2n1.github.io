---
title: "Chemistry::Ring::Find(3)"
name: "chemistry-ring-find"
section: "3"
letter: "c"
url: "/docs/linux/man/3-chemistry-ring-find/"
description: "Chemistry::Ring::Find – Find the rings (cycles) in a molecule"
---

<p>Chemistry::Ring::Find – Find the rings (cycles) in a molecule</p> <h2>SYNOPSIS</h2>
<pre><code>    use Chemistry::Ring::Find ':all';
    # find the smallest ring containing $atom
    my $ring = find_ring($atom);
    # find all the rings containing $bond
    my @rings = find_ring($bond, all =&gt; 1);
    # see below for more options
    # find the six 4-atom rings in cubane
    @rings = find_rings($cubane);
    # find a cubane SSSR with five rings
    @rings = find_rings($cubane, sssr =&gt; 1);</code></pre><h2>DESCRIPTION</h2>
<p>The Chemistry::Ring::Find module implements a breadth-first ring finding algorithm, and it can find all rings that contain a given atom or bond, the Smallest Set of Smallest Rings (SSSR), or the &quot;almost SSSR&quot;, which is an unambiguous set of rings for cases such as cubane.The algorithms are based on ideas from:</p>
<p>1) Leach, A. R.; Dolata, D. P.; Prout, P. Automated Conformational Analysis and Structure Generation: Algorithms for Molecular Perception J. Chem. Inf. Comput. Sci. 1990, 30, 316-324</p>
<p>2) Figueras, J. Ring perception using breadth-first search. J. Chem. Inf. Comput. Sci. 1996, 36, 986-991.</p>
<p>Ref. 2 is only used for find_ring, not for find_rings, because it has been shown that the overall SSSR method in ref 2 has bugs. Ref 1 inspired find_rings, which depends on find_ring.</p>
<p>This module is part of the PerlMol project, &lt;http://www.perlmol.org/&gt;.</p> <h2>FUNCTIONS</h2>
<p>These functions may be exported explicitly, or all by using the :all tag, but nothing is exported by default.</p>
<dl> 
<dt>find_ring($origin, %opts)</dt> 
<dd>Find the smallest ring containing $origin, which may be either an atom or a bond. Returns a Chemistry::Ring object. Options:</dd>
</dl> <dl> 
<dt>all</dt> 
<dd>If true, find all the rings containing $origin. If false, return the first ring found. Defaults to false. &quot;All&quot; is supposed to include only &quot;simple&quot; rings, that is, rings that are not a combination of smaller rings.</dd> 
<dt>min</dt> 
<dd>Only find rings with a the given minimum size. Defaults to zero.</dd> 
<dt>max</dt> 
<dd>Only find rings up to the given maximium size. Defaults to unlimited size.</dd> 
<dt>size</dt> 
<dd>Only find rings with this size. Same as setting min and max to the same size. Default: unspecified.</dd> 
<dt>exclude</dt> 
<dd>An array reference containing a list of atoms that must NOT be present in the ring. Defaults to the empty list.</dd> 
<dt>mirror</dt> 
<dd>If true, find each ring twice (forwards and backwards). Defaults to false.</dd>
</dl> 
<dl> 
<dt>@rings = find_rings($mol, %options)</dt> 
<dd>Find &quot;all&quot; the rings in the molecule. In general it return the Smallest Set of Smallest Rings (SSSR). However, since it is well known that the SSSR is not unique for molecules such as cubane (where the SSSR consists of five unspecified four-member rings, even if the symmetry of the molecule would suggest that the six faces of the cube are equivalent), in such cases find_rings will return a non-ambiguous &quot;non-smallest&quot; set of smallest rings, unless the &quot;sssr&quot; option is given. For example,  <pre>    @rings = find_rings($cubane);
    # returns SIX four-member rings
    @rings = find_rings($cubane, sssr =&gt; 1);
    # returns FIVE four-member rings (an unspecified subset of
    # the six rings above.)
    </pre> </dd>
</dl> <h2>BUGS</h2>
<p>The &quot;all&quot; option in find_ring doesn't quite work as expected. It finds all simple rings and some bridged rings. It never finds fused rings (which is good).</p> <h2>SOURCE CODE REPOSITORY</h2>
<p>&lt;https://github.com/perlmol/Chemistry-Ring&gt;</p> <h2>SEE ALSO</h2>
<p>Chemistry::Ring</p> <h2>AUTHOR</h2>
<p>Ivan Tubert-Brohman &lt;itub@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2009 Ivan Tubert-Brohman. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
