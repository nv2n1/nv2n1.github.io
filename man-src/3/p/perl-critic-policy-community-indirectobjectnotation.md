---
title: "Perl::Critic::Policy::Community::IndirectObjectNotation(3)"
name: "perl-critic-policy-community-indirectobjectnotation"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-community-indirectobjectnotation/"
description: "Perl::Critic::Policy::Community::IndirectObjectNotation – Don't call methods indirectly"
---

<p>Perl::Critic::Policy::Community::IndirectObjectNotation – Don't call methods indirectly</p> <h2>DESCRIPTION</h2>
<p>Perl allows a form of method call where the method name is first, followed by the invocant (class or object to call the method on), then the argument list. This is an unfortunate legacy syntax that should no longer be used. See &quot;Indirect Object Syntax&quot; in perlobj and &quot;REFERENCES&quot; in indirect for more information.</p>

<pre> my $obj = new My::Class @args;   # not ok
 my $obj = My::Class-&gt;new(@args); # ok
</pre>
<p>It is difficult to detect indirect object notation by static analysis, so this policy only forbids the &quot;new&quot; method call by default, as it is highly unlikely to be the name of a standard subroutine call. Consider using the indirect pragma to cause the code to warn or die when indirect object notation is used.</p>
<p>On Perl 5.32 or newer (or automatically with &quot;use v5.36&quot; or newer), &quot;The 'indirect' feature&quot; in feature can be disabled to prevent the parser from interpreting syntax as indirect object notation.</p>
<p>This policy is a subclass of the Perl::Critic core policy Perl::Critic::Policy::Objects::ProhibitIndirectSyntax, and performs the same function but in the &quot;community&quot; theme.</p> <h2>AFFILIATION</h2>
<p>This policy is part of Perl::Critic::Community.</p> <h2>CONFIGURATION</h2>
<p>This policy can be configured, in the same way as its parent policy Perl::Critic::Policy::Objects::ProhibitIndirectSyntax, to attempt to forbid additional method names from being called indirectly. Be aware this may lead to false positives as it is difficult to detect indirect object notation by static analysis. The &quot;new&quot; subroutine is always forbidden in addition to these.</p>

<pre> [Community::IndirectObjectNotation]
 forbid = create destroy
</pre> <h2>AUTHOR</h2>
<p>Dan Book, &quot;dbook@cpan.org&quot;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2015, Dan Book.</p>
<p>This library is free software; you may redistribute it and/or modify it under the terms of the Artistic License version 2.0.</p> <h2>SEE ALSO</h2>
<p>Perl::Critic, indirect</p>
