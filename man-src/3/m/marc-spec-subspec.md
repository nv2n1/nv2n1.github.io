---
title: "MARC::Spec::Subspec(3)"
name: "marc-spec-subspec"
section: "3"
letter: "m"
url: "/docs/linux/man/3-marc-spec-subspec/"
description: "MARC::Spec::Subspec – subspec specification"
---

<p>MARC::Spec::Subspec – subspec specification</p> <h2>SYNOPSIS</h2>
<pre><code>    use MARC::Spec;
    use MARC::Spec::Subspec;
    use MARC::Spec::Comparisonstring;
    
    # create an empty subspec
    my $subspec = MARC::Spec::Subspec-&gt;new;
    
    # create the subterms
    my $ms  = MARC::Spec::parse('245$a')';
    my $cmp = MARC::Spec::Comparisonstring-&gt;new('Perl');
    
    # add subterms to subspec
    $subspec-&gt;left($ms);
    $subspec-&gt;right($cmp);
    $subspec-&gt;operator('=');
    
    say $subspec-&gt;subterms;     # '245$a=\Perl'</code></pre><h2>DESCRIPTION</h2>
<p>MARC::Spec::Subspec is the subspec specification of a MARC::Spec.</p>
<p>See MARCspec - A common MARC record path language &lt;http://marcspec.github.io/MARCspec/&gt; for further details on the syntax.</p> <h2>METHODS</h2> <h3>new</h3>
<p>Create a new MARC::Spec::Subspec instance.</p> <h3>to_string</h3>
<p>Returns the spec as a string.</p> <h2>ATTRIBUTES</h2> <h3>left</h3>
<p>Obligatory. The left subterm: a MARCspec as a string.</p> <h3>right</h3>
<p>Obligatory. The right subterm: a MARCspec as a string.</p> <h3>operator</h3>
<p>One of &quot;=&quot;, &quot;!=&quot;, &quot;~&quot;, &quot;!~&quot;, &quot;!&quot;, or &quot;?&quot;. Default is &quot;?&quot;.</p> <h2>AUTHOR</h2>
<p>Carsten Klee &quot;&lt;klee at cpan.org&gt;&quot;</p> <h2>CONTRIBUTORS</h2>
<dl> 
<dt>•</dt> 
<dd>Johann Rolschewski, &quot;&lt;jorol at cpan&gt;&quot;</dd>
</dl> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2016 by Carsten Klee.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>BUGS</h2>
<p>Please report any bugs to &lt;https://github.com/MARCspec/MARC-Spec/issues&gt;</p> <h2>SEE ALSO</h2>
<ul> <li>MARC::Spec</li> <li>MARC::Spec::Field</li> <li>MARC::Spec::Subfield</li> <li>MARC::Spec::Indicator</li> <li>MARC::Spec::Structure</li> <li>MARC::Spec::Comparisonstring</li> <li>MARC::Spec::Parser</li>
</ul>
