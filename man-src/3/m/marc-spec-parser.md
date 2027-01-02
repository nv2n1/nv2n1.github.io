---
title: "MARC::Spec::Parser(3)"
name: "marc-spec-parser"
section: "3"
letter: "m"
url: "/docs/linux/man/3-marc-spec-parser/"
description: "MARC::Spec::Parser – parses a MARCspec as string"
---

<p>MARC::Spec::Parser – parses a MARCspec as string</p> <h2>SYNOPSIS</h2>
<pre><code>    use MARC::Spec::Parser;
    
    my $parser = MARC::Spec::Parser-&gt;new('245$a');
    
    my $ms = $parser-&gt;marcspec;
    say ref $ms; # MARC::Spec</code></pre><h2>DESCRIPTION</h2>
<p>MARC::Spec::Parser parses a MARCspec as string into a MARC::Spec. MARC::Spec is a MARCspec - A common MARC record path language &lt;http://marcspec.github.io/MARCspec/&gt; parser and validator.</p> <h2>METHODS</h2> <h3>new(Str)</h3>
<p>Create a new MARC::Spec::Parser instance. Parameter must be a MARCspec as string.</p> <h2>ATTRIBUTES</h2> <h3>spec</h3>
<p>Obligatory. The parameter string the MARC::Spec::Parser was instantiated with.</p> <h3>marcspec</h3>
<p>Instance of MARC::Spec.</p> <h2>AUTHOR</h2>
<p>Carsten Klee &quot;&lt;klee at cpan.org&gt;&quot;</p> <h2>CONTRIBUTORS</h2>
<dl> 
<dt>•</dt> 
<dd>Johann Rolschewski, &quot;&lt;jorol at cpan&gt;&quot;</dd>
</dl> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2016 by Carsten Klee.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>BUGS</h2>
<p>Please report any bugs to &lt;https://github.com/MARCspec/MARC-Spec/issues&gt;</p> <h2>SEE ALSO</h2>
<ul> <li>MARC::Spec</li> <li>MARC::Spec::Field</li> <li>MARC::Spec::Subfield</li> <li>MARC::Spec::Indicator</li> <li>MARC::Spec::Subspec</li> <li>MARC::Spec::Structure</li> <li>MARC::Spec::Comparisonstring</li>
</ul>
