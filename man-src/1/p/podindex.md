---
title: "podindex(1)"
name: "podindex"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podindex/"
description: "podindex – build index from pods"
---

<p>podindex – build index from pods</p> <h2>SYNOPSYS</h2>
<p>podindex [options] &lt;pod(s)&gt;...</p>
<p>Reads pod(s) and prints an index to stdout. Options:</p>

<pre>    --package=PACKAGE   precede the index by a perl package declaration
    --help              this help
    --version           print version number
</pre> <h2>DESCRIPTION</h2>
<p>This is a simple wrapper script around Pod::Index::Builder. It parses the POD files given as arguments, finds all X&lt;&gt; entries, generates an index and prints it to standard output.</p> <h2>OPTIONS</h2>
<dl> 
<dt>package</dt> 
<dd>If given, it will place the index in the __DATA__ section of a perl package. For example,  <pre>    podindex --package=perlindex perlop.pod
    </pre> <p>outputs something like this:</p>  <pre>        package perlindex;
        1;
        __DATA__
        !       perlsyn 116     DESCRIPTION
        !       perlop  207     Symbolic Unary Operators
        !=      perlop  436     Equality Operators
        !~      perlop  242     DESCRIPTION
    </pre> <p>This is used so that an index can be placed in @INC and found easily (See Pod::Index::Search).</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>Pod::Index, Pod::Index::Builder, perlpod</p> <h2>AUTHOR</h2>
<p>Ivan Tubert-Brohman &lt;itub@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2005 Ivan Tubert-Brohman. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
