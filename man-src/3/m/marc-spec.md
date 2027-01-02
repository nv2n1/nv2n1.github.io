---
title: "MARC::Spec(3)"
name: "marc-spec"
section: "3"
letter: "m"
url: "/docs/linux/man/3-marc-spec/"
description: "MARC::Spec – A MARCspec parser and builder"
---

<p>MARC::Spec – A MARCspec parser and builder</p> <h2>SYNOPSIS</h2>
<pre><code>    use MARC::Spec;
    
    # Parsing MARCspec from a string
    my $ms = MARC::Spec::parse('246[0-1]$f{245$h~\[microform\]|245$h~\microfilm}');
    # Structure
    say ref $ms;                                             # MARC::Spec
    say ref $ms-&gt;field;                                      # MARC::Spec::Field
    say ref $ms-&gt;subfields;                                  # ARRAY
    say ref $ms-&gt;subfields-&gt;[0];                             # MARC::Spec::Subfield
    say ref $ms-&gt;subfields-&gt;[0]-&gt;subspecs;                   # ARRAY
    say ref $ms-&gt;subfields-&gt;[0]-&gt;subspecs-&gt;[0];              # ARRAY
    say ref $ms-&gt;subfields-&gt;[0]-&gt;subspecs-&gt;[0]-&gt;[1];         # MARC::Spec::Subspec
    say ref $ms-&gt;subfields-&gt;[0]-&gt;subspecs-&gt;[0]-&gt;[1]-&gt;left;   # MARC::Spec
    say ref $ms-&gt;subfields-&gt;[0]-&gt;subspecs-&gt;[0]-&gt;[1]-&gt;right;  # MARC::Spec::Comparisonstring
    # Access to attributes
    say $ms-&gt;field-&gt;base;                                                    # 246[0-1]
    say $ms-&gt;field-&gt;tag;                                                     # 246
    say $ms-&gt;field-&gt;index_start;                                             # 0
    say $ms-&gt;field-&gt;index_end;                                               # 1
    say $ms-&gt;field-&gt;index_length;                                            # 2
    say $ms-&gt;subfields-&gt;[0]-&gt;base;                                           # 'f[0-#]'
    say $ms-&gt;subfields-&gt;[0]-&gt;code;                                           # 'f'
    say $ms-&gt;subfields-&gt;[0]-&gt;index_start;                                    # 0
    say $ms-&gt;subfields-&gt;[0]-&gt;index_end;                                      # '#'
    say $ms-&gt;subfields-&gt;[0]-&gt;subspecs-&gt;[0]-&gt;[0]-&gt;subterms;                   # '245$h~\[microform\]'
    say $ms-&gt;subfields-&gt;[0]-&gt;subspecs-&gt;[0]-&gt;[0]-&gt;left-&gt;field-&gt;tag;           # 245
    say $ms-&gt;subfields-&gt;[0]-&gt;subspecs-&gt;[0]-&gt;[0]-&gt;left-&gt;field-&gt;index_length;  # -1
    say $ms-&gt;subfields-&gt;[0]-&gt;subspecs-&gt;[0]-&gt;[0]-&gt;left-&gt;subfields-&gt;[0]-&gt;code; # 'h'
    say $ms-&gt;subfields-&gt;[0]-&gt;subspecs-&gt;[0]-&gt;[0]-&gt;right-&gt;comparable;          # '[microform]'
    say $ms-&gt;subfields-&gt;[0]-&gt;subspecs-&gt;[0]-&gt;[1]-&gt;right-&gt;comparable;          # 'microfilm'
    
    # creating MARCspec from scratch
    my $field    =  MARC::Spec::Field-&gt;new('245');
    my $subfield = MARC::Spec::Subfield-&gt;new('a');
    my $spec     = MARC::Spec-&gt;new($field);
    $spec-&gt;add_subfield($subfield);</code></pre><h2>DESCRIPTION</h2>
<p>MARC::Spec is a MARCspec - A common MARC record path language &lt;http://marcspec.github.io/MARCspec/&gt; parser and builder.</p> <h2>FUNCTIONS</h2> <h3>parse(Str)</h3>
<p>Parses a MARCspec as string and returns an instance of MARC::Spec.</p> <h2>METHODS</h2> <h3>new(MARC::Spec::Field)</h3>
<p>Create a new MARC::Spec instance. Parameter must be an instance of MARC::Spec::Field.</p> <h3>add_subfield(MARC::Spec::Subfield)</h3>
<p>Appends a subfield to the array of the attribute subfields. Parameter must be an instance of MARC::Spec::Subfield.</p> <h3>add_subfields(ArrayRef[MARC::Spec::Subfield])</h3>
<p>Appends subfields to the array of the attribute subfields. Parameter must be an ArrayRef and elements must be instances of MARC::Spec::Subfield.</p> <h2>PREDICATES</h2> <h3>has_subfields</h3>
<p>Returns true if attribute subfields has an value and false otherwise.</p> <h3>has_indicator</h3>
<p>Returns true if attribute indicator has an value and false otherwise.</p> <h2>ATTRIBUTES</h2> <h3>field</h3>
<p>Obligatory. Attribute field is an instance of MARC::Spec::Field.</p> <h3>subfields</h3>
<p>If defined, subfields is an array of instances of MARC::Spec::Subfield.</p> <h3>indicator</h3>
<p>If defined, indicator is an instance of MARC::Spec::Indicator.</p> <h2>AUTHOR</h2>
<p>Carsten Klee &quot;&lt;klee at cpan.org&gt;&quot;</p> <h2>CONTRIBUTORS</h2>
<dl> 
<dt>•</dt> 
<dd>Johann Rolschewski, &quot;&lt;jorol at cpan&gt;&quot;</dd>
</dl> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2016 by Carsten Klee.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>BUGS</h2>
<p>Please report any bugs to &lt;https://github.com/MARCspec/MARC-Spec/issues&gt;</p> <h2>SEE ALSO</h2>
<ul> <li>MARC::Spec::Field</li> <li>MARC::Spec::Subfield</li> <li>MARC::Spec::Indicator</li> <li>MARC::Spec::Subspec</li> <li>MARC::Spec::Structure</li> <li>MARC::Spec::Comparisonstring</li> <li>MARC::Spec::Parser</li>
</ul>
