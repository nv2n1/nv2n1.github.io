---
title: "MARC::Spec::Indicator(3)"
name: "marc-spec-indicator"
section: "3"
letter: "m"
url: "/docs/linux/man/3-marc-spec-indicator/"
description: "MARC::Spec::Indicator – indicator specification"
---

<p>MARC::Spec::Indicator – indicator specification</p> <h2>SYNOPSIS</h2>
<pre><code>    use MARC::Spec::Indicator;
    
    my $indicator = MARC::Spec::Indicator-&gt;new('2');
    say ref $indicator;           # MARC::Spec::Indicator
    say $field-&gt;position;         # 2</code></pre><h2>DESCRIPTION</h2>
<p>MARC::Spec::Indicator is the indicator specification of a MARC::Spec.</p>
<p>See MARCspec - A common MARC record path language &lt;http://marcspec.github.io/MARCspec/&gt; for further details on the syntax.</p> <h2>METHODS</h2> <h3>new(Str)</h3>
<p>Create a new MARC::Spec::Indicator instance. Parameter must be a valid MARCspec indicatorPosition.</p> <h3>add_subspec(MARC::Spec::Subspec)</h3>
<p>Appends a subspec to the array of the attribute subspecs. Parameter must be an instance of MARC::Spec::Subspec.</p> <h3>add_subspecs(ArrayRef[MARC::Spec::Subspec])</h3>
<p>Appends subspecs to the array of the attribute subspecs. Parameter must be an ArrayRef and elements must be instances of MARC::Spec::Subspec.</p> <h3>to_string</h3>
<p>Returns the spec as a string.</p> <h2>PREDICATES</h2> <h3>has_position</h3>
<p>True if attribute position has an value and false otherwise.</p> <h3>has_subspecs</h3>
<p>Returns true if attribute subspecs has an value and false otherwise.</p> <h2>ATTRIBUTES</h2>
<p>Some attributes are inherited from MARC::Spec::Structure.</p> <h3>base</h3>
<p>Obligatory. Scalar. The base Field spec without subspecs.</p> <h3>position</h3>
<p>Obligatory. The indicator position.</p> <h3>subspecs</h3>
<p>Optional. An array of instances of MARC::Spec::Subspec, thus all subspecs in this array MUST be validated as a combination with the boolean 'AND', and/or an array of arrays (AoA) of instances of MARC::Spec::Subspec, thus all subspecs in this AoA must be validated as a combination with the boolean 'OR'.</p>
<p>See MARC::Spec::Subspec for description of attributes of MARC::Spec::Subspec.</p> <h2>AUTHOR</h2>
<p>Carsten Klee &quot;&lt;klee at cpan.org&gt;&quot;</p> <h2>CONTRIBUTORS</h2>
<dl> 
<dt>•</dt> 
<dd>Johann Rolschewski, &quot;&lt;jorol at cpan&gt;&quot;</dd>
</dl> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2016 by Carsten Klee.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>BUGS</h2>
<p>Please report any bugs to &lt;https://github.com/MARCspec/MARC-Spec/issues&gt;</p> <h2>SEE ALSO</h2>
<ul> <li>MARC::Spec</li> <li>MARC::Spec::Field</li> <li>MARC::Spec::Subfield</li> <li>MARC::Spec::Subspec</li> <li>MARC::Spec::Structure</li> <li>MARC::Spec::Comparisonstring</li> <li>MARC::Spec::Parser</li>
</ul>
