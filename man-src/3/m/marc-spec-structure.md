---
title: "MARC::Spec::Structure(3)"
name: "marc-spec-structure"
section: "3"
letter: "m"
url: "/docs/linux/man/3-marc-spec-structure/"
description: "MARC::Spec::Structure – base class"
---

<p>MARC::Spec::Structure – base class</p> <h2>SYNOPSIS</h2>
<pre><code>    use MARC::Spec::Field;
    
    # create a new field
    my $field = MARC::Spec::Field-&gt;new('246');
    
    # field does inherit all attributes, predicates and methods
    say $field-&gt;DOES('MARC::Spec::Structure'); # 1</code></pre><h2>DESCRIPTION</h2>
<p>Is the base class for MARC::Spec::Field and MARC::Spec::Subfield.</p> <h2>METHODS</h2> <h3>set_index_start_end (Str)</h3>
<p>Sets MARC::Spec::Structure::$index_start and MARC::Spec::Structure::$index_end from an index position or range.</p> <h3>set_char_start_end (Str)</h3>
<p>Sets MARC::Spec::Structure::$char_start and MARC::Spec::Structure::$char_end from an character position or range.</p> <h3>add_subspec(MARC::Spec::Subspec)</h3>
<p>Appends a subspec to the array of the attribute subspecs. Parameter must be an instance of MARC::Spec::Subspec.</p> <h3>add_subspecs(ArrayRef[MARC::Spec::Subspec])</h3>
<p>Appends subspecs to the array of the attribute subspecs. Parameter must be an ArrayRef and elements must be instances of MARC::Spec::Subspec.</p> <h2>PREDICATES</h2> <h3>has_char_start</h3>
<p>True if attribute char_start has an value and false otherwise.</p> <h3>has_char_end</h3>
<p>True if attribute char_end has an value and false otherwise.</p> <h3>has_char_pos</h3>
<p>True if attribute char_pos has an value and false otherwise.</p> <h3>has_subspecs</h3>
<p>Returns true if attribute subspecs has an value and false otherwise.</p> <h2>ATTRIBUTES</h2> <h3>base</h3>
<p>Obligatory. Scalar. Normalized MARCspec without Subspecs.</p> <h3>char_start</h3>
<p>If defined, the beginning character position of a character position or range.</p> <h3>char_end</h3>
<p>If defined, the ending character position of a character position or range. Only present if MARC::Spec::Structure::$char_start is defined.</p> <h3>char_length</h3>
<p>The difference of MARC::Spec::Structure::$char_start and MARC::Spec::Structure::$char_end if both are numeric (or else -1). Only present if MARC::Spec::Structure::$char_start is defined.</p> <h3>char_pos</h3>
<p>If defined, the character position or range. Only present if MARC::Spec::Structure::$char_start is defined.</p> <h3>index_start</h3>
<p>Obligatory. The beginning index of field repetitions. Maybe a positiv integer or the character '#'. Default is 0.</p> <h3>index_end</h3>
<p>Obligatory. The ending index of field repetitions. Maybe a positiv integer or the character '#'. Default is '#'.</p> <h3>index_length</h3>
<p>Obligatory. The difference of MARC::Spec::Structure::$index_start and MARC::Spec::Structure::$index_end if both are numeric. Default is -1.</p> <h2>AUTHOR</h2>
<p>Carsten Klee &quot;&lt;klee at cpan.org&gt;&quot;</p> <h2>CONTRIBUTORS</h2>
<dl> 
<dt>•</dt> 
<dd>Johann Rolschewski, &quot;&lt;jorol at cpan&gt;&quot;</dd>
</dl> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2016 by Carsten Klee.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>BUGS</h2>
<p>Please report any bugs to &lt;https://github.com/MARCspec/MARC-Spec/issues&gt;</p> <h2>SEE ALSO</h2>
<ul> <li>MARC::Spec</li> <li>MARC::Spec::Field</li> <li>MARC::Spec::Subfield</li> <li>MARC::Spec::Indicator</li> <li>MARC::Spec::Subspec</li> <li>MARC::Spec::Comparisonstring</li> <li>MARC::Spec::Parser</li>
</ul>
