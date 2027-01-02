---
title: "Perl::Critic::Policy::Community::LexicalForeachIterator(3)"
name: "perl-critic-policy-community-lexicalforeachiterator"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-community-lexicalforeachiterator/"
description: "Perl::Critic::Policy::Community::LexicalForeachIterator – Don't use undeclared foreach loop iterators"
---

<p>Perl::Critic::Policy::Community::LexicalForeachIterator – Don't use undeclared foreach loop iterators</p> <h2>DESCRIPTION</h2>
<p>It's possible to use a variable that's already been declared as the iterator for a foreach loop, but this will localize the variable to the loop and its value will be reverted after the loop is done. Always declare the loop iterator in the lexical scope of the loop with &quot;my&quot;.</p>

<pre> foreach $foo (...) {...}    # not ok
 for $bar (...) {...}        # not ok
 foreach my $foo (...) {...} # ok
 for my $bar (...) {...}     # ok
</pre>
<p>This policy is a subclass of the Perl::Critic core policy Perl::Critic::Policy::Variables::RequireLexicalLoopIterators, and performs the same function but in the &quot;community&quot; theme.</p> <h2>AFFILIATION</h2>
<p>This policy is part of Perl::Critic::Community.</p> <h2>CONFIGURATION</h2>
<p>This policy is not configurable except for the standard options.</p> <h2>AUTHOR</h2>
<p>Dan Book, &quot;dbook@cpan.org&quot;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2015, Dan Book.</p>
<p>This library is free software; you may redistribute it and/or modify it under the terms of the Artistic License version 2.0.</p> <h2>SEE ALSO</h2>
<p>Perl::Critic</p>
