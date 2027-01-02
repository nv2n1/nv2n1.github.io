---
title: "MARC::Spec::Comparisonstring(3)"
name: "marc-spec-comparisonstring"
section: "3"
letter: "m"
url: "/docs/linux/man/3-marc-spec-comparisonstring/"
description: "MARC::Spec::Comparisonstring – comparison string specification"
---

<p>MARC::Spec::Comparisonstring – comparison string specification</p> <h2>SYNOPSIS</h2>
<pre><code>    use MARC::Spec;
    
    my $ms = MARC::Spec-&gt;new('245{$a~\marc});
    say ref $ms-&gt;field-&gt;subspecs-&gt;[0]-&gt;rightSubTerm;  # MARC::Spec::Comparisonstring</code></pre><h2>DESCRIPTION</h2>
<p>MARC::Spec::Comparisonstring is the comparison string specification of a MARC::Spec. See MARCspec - A common MARC record path language &lt;http://marcspec.github.io/MARCspec/&gt; for further details on the syntax.</p> <h2>METHODS</h2> <h3>new</h3>
<p>Create a new MARC::Spec::Comparisonstring instance.</p> <h3>to_string</h3>
<p>Returns the spec as a string.</p> <h2>ATTRIBUTES</h2> <h3>raw</h3>
<p>Obligatory. The raw comparison string with escaped characters.</p> <h3>comparable</h3>
<p>Obligatory. The comparison string without the escaping &quot;\&quot;.</p> <h2>AUTHOR</h2>
<p>Carsten Klee &quot;&lt;klee at cpan.org&gt;&quot;</p> <h2>CONTRIBUTORS</h2>
<dl> 
<dt>•</dt> 
<dd>Johann Rolschewski, &quot;&lt;jorol at cpan&gt;&quot;</dd>
</dl> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2016 by Carsten Klee.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>BUGS</h2>
<p>Please report any bugs to &lt;https://github.com/MARCspec/MARC-Spec/issues&gt;</p> <h2>SEE ALSO</h2>
<ul> <li>MARC::Spec</li> <li>MARC::Spec::Field</li> <li>MARC::Spec::Subfield</li> <li>MARC::Spec::Indicator</li> <li>MARC::Spec::Subspec</li> <li>MARC::Spec::Structure</li> <li>MARC::Spec::Parser</li>
</ul>
