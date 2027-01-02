---
title: "Chemistry::File::MDLMol(3)"
name: "chemistry-file-mdlmol"
section: "3"
letter: "c"
url: "/docs/linux/man/3-chemistry-file-mdlmol/"
description: "Chemistry::File::MDLMol – MDL molfile reader/writer"
---

<p>Chemistry::File::MDLMol – MDL molfile reader/writer</p> <h2>SYNOPSIS</h2>
<pre><code>    use Chemistry::File::MDLMol;
    # read a molecule
    my $mol = Chemistry::Mol-&gt;read('myfile.mol');
    # write a molecule
    $mol-&gt;write("myfile.mol");
    # use a molecule as a query for substructure matching
    use Chemistry::Pattern;
    use Chemistry::Ring;
    Chemistry::Ring::aromatize_mol($mol);
    my $patt = Chemistry::Pattern-&gt;read('query.mol');
    if ($patt-&gt;match($mol)) {
        print "it matches!\n";
    }</code></pre><h2>DESCRIPTION</h2>
<p>MDL Molfile (V2000) reader/writer.</p>
<p>This module automatically registers the 'mdl' format with Chemistry::Mol.</p>
<p>The first three lines of the molfile are stored as $mol-&gt;name, $mol-&gt;attr(&quot;mdlmol/line2&quot;), and $mol-&gt;attr(&quot;mdlmol/comment&quot;).</p>
<p>This version only reads and writes some of the information available in a molfile: it reads coordinates, atom and bond types, charges, isotopes, radicals, and atom lists. It does not read other things such as stereochemistry, 3d properties, etc.</p>
<p>This module is part of the PerlMol project, &lt;https://github.com/perlmol&gt;.</p> <h3>Query properties</h3>
<p>The MDL molfile format supports query properties such as atom lists, and special bond types such as &quot;single or double&quot;, &quot;single or aromatic&quot;, &quot;double or aromatic&quot;, &quot;ring bond&quot;, or &quot;any&quot;. These properties are supported by this module in conjunction with Chemistry::Pattern. However, support for query properties is currently read-only, and the other properties listed in the specification are not supported yet.</p>
<p>So that atom and bond objects can use these special query options, the conditions are represented as Perl subroutines. The generated code can be read from the 'mdlmol/test_sub' attribute:</p>

<pre>    $atom-&gt;attr('mdlmol/test_sub');
    $bond-&gt;attr('mdlmol/test_sub');
</pre>
<p>This may be useful for debugging, such as when an atom doesn't seem to match as expected.</p> <h3>Aromatic Queries</h3>
<p>To be able to search for aromatic substructures are represented by Kekule structures, molfiles that are read as patterns (with &quot;Chemistry::Pattern-&quot;read) are aromatized automatically by using the Chemistry::Ring module. The default bond test from Chemistry::Pattern::Bond is overridden by one that checks the aromaticity in addition to the bond order. The test is,</p>

<pre>    $patt-&gt;aromatic ?  $bond-&gt;aromatic 
        : (!$bond-&gt;aromatic &amp;&amp; $patt-&gt;order == $bond-&gt;order);
</pre>
<p>That is, aromatic pattern bonds match aromatic bonds, and aliphatic pattern bonds match aliphatic bonds with the same bond order.</p> <h2>SOURCE CODE REPOSITORY</h2>
<p>&lt;https://github.com/perlmol/Chemistry-File-MDLMol&gt;</p> <h2>SEE ALSO</h2>
<p>Chemistry::Mol</p>
<p>The MDL file format specification. &lt;https://discover.3ds.com/ctfile-documentation-request-form#_ga=2.229779804.1581205944.1643725102-a2d5f010-6f4c-11ec-a2da-e3641d195888&gt;, &lt;https://discover.3ds.com/sites/default/files/2020-08/biovia_ctfileformats_2020.pdf&gt;, &lt;https://web.archive.org/web/20070927033700/http://www.mdl.com/downloads/public/ctfile/ctfile.pdf&gt;, or Arthur Dalby et al., J. Chem. Inf. Comput. Sci, 1992, 32, 244-255. &lt;https://doi.org/10.1021/ci00007a012&gt;.</p> <h2>AUTHOR</h2>
<p>Ivan Tubert-Brohman &lt;itub@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2009 Ivan Tubert-Brohman. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
