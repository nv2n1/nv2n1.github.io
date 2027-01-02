---
title: "Chemistry::File::Dumper(3)"
name: "chemistry-file-dumper"
section: "3"
letter: "c"
url: "/docs/linux/man/3-chemistry-file-dumper/"
description: "Chemistry::File::Dumper – Read and write molecules via Data::Dumper"
---

<p>Chemistry::File::Dumper – Read and write molecules via Data::Dumper</p> <h2>SYNOPSIS</h2>
<pre><code>    use Chemistry::File::Dumper;
    my $mol = Chemistry::Mol-&gt;read("mol.pl");
    print $mol-&gt;print(format =&gt; dumper);
    $mol-&gt;write("mol.pl", format =&gt; "dumper");</code></pre><h2>DESCRIPTION</h2>
<p>This module hooks the Data::Dumper Perl core module to the Chemistry::File API, allowing you to dump and undump Chemistry::Mol objects easily. This module automatically registers the &quot;dumper&quot; format with Chemistry::Mol.</p>
<p>For purposes of automatic file type guessing, this module assumes that dumped files end in &quot;.pl&quot;.</p>
<p>This module is useful mainly for debugging purposes, as it dumps <i>all</i> the information available in an object, in a reproducible way (so you can use it to compare molecule objects). However, it wouldn't be a good idea to use it to read untrusted files, because they may contain arbitrary Perl code.</p> <h2>OPTIONS</h2>
<p>The following options can be used when writing a molecule either as a file or as a string.</p>
<dl> 
<dt>dumper_indent</dt> 
<dd>Value to give to Data::Dumper::Indent. Default is 1.</dd> 
<dt>dumper_purity</dt> 
<dd>Value to give to Data::Dumper::Purity. Default is 1.</dd>
</dl>
<p>There are no special options for reading.</p> <h2>SOURCE CODE REPOSITORY</h2>
<p>&lt;https://github.com/perlmol/Chemistry-Mol&gt;</p> <h2>SEE ALSO</h2>
<p>Chemistry::Mol, Chemistry::File, Data::Dumper</p> <h2>AUTHOR</h2>
<p>Ivan Tubert-Brohman &lt;itub@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2005 Ivan Tubert-Brohman. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
