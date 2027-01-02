---
title: "Chemistry::File::SDF(3)"
name: "chemistry-file-sdf"
section: "3"
letter: "c"
url: "/docs/linux/man/3-chemistry-file-sdf/"
description: "Chemistry::File::SDF – MDL Structure Data File reader/writer"
---

<p>Chemistry::File::SDF – MDL Structure Data File reader/writer</p> <h2>SYNOPSIS</h2>
<pre><code>    use Chemistry::File::SDF;
    # Simple interface (all at once)
    # read all the molecules in the file
    my @mols = Chemistry::Mol-&gt;read('myfile.sdf');
    # assuming that the file includes a &lt;PKA&gt; data item...
    print $mols[0]-&gt;attr("sdf/data")-&gt;{PKA}; 
    # write a bunch of molecules to an SDF file
    Chemistry::Mol-&gt;write('myfile.sdf', mols =&gt; \@mols);
    # or write just one molecule
    $mol-&gt;write('myfile.sdf');
    # Low level interface (one at a time)
    # create reader
    my $reader = Chemistry::Mol-&gt;file('myfile.sdf');
    $reader-&gt;open('&lt;');
    while (my $mol = $reader-&gt;read_mol($reader-&gt;fh)) {
        # do something with $mol
    }</code></pre><h2>DESCRIPTION</h2>
<p>MDL SDF (V2000) reader.</p>
<p>This module automatically registers the 'sdf' format with Chemistry::Mol.</p>
<p>The parser returns a list of Chemistry::Mol objects. SDF data can be accessed by the $mol-&gt;attr method. Attribute names are stored as a hash ref at the &quot;sdf/data&quot; attribute, as shown in the synopsis. When a data item has a single line in the SDF file, the attribute is stored as a string; when there's more than one line, they are stored as an array reference. The rest of the information on the line that holds the field name is ignored.</p>
<p>This module is part of the PerlMol project, &lt;https://github.com/perlmol&gt;.</p> <h2>CAVEATS</h2>
<p>Note that by storing the SDF data as a hash, there can be only one field with a given name. The SDF format description is not entirely clear in this regard. Also note that SDF data field names are considered to be case-sensitive.</p> <h2>SOURCE CODE REPOSITORY</h2>
<p>&lt;https://github.com/perlmol/Chemistry-File-MDLMol&gt;</p> <h2>SEE ALSO</h2>
<p>Chemistry::Mol</p>
<p>The MDL file format specification. &lt;http://www.mdl.com/downloads/public/ctfile/ctfile.pdf&gt; or Arthur Dalby et al., J. Chem. Inf. Comput. Sci, 1992, 32, 244-255.</p> <h2>AUTHOR</h2>
<p>Ivan Tubert-Brohman &lt;itub@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2009 Ivan Tubert-Brohman. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
