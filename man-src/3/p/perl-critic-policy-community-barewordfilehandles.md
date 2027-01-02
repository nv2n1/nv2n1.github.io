---
title: "Perl::Critic::Policy::Community::BarewordFilehandles(3)"
name: "perl-critic-policy-community-barewordfilehandles"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-community-barewordfilehandles/"
description: "Perl::Critic::Policy::Community::BarewordFilehandles – Don't use bareword filehandles other than built-ins"
---

<p>Perl::Critic::Policy::Community::BarewordFilehandles – Don't use bareword filehandles other than built-ins</p> <h2>DESCRIPTION</h2>
<p>Bareword filehandles are allowed in open() as a legacy feature, but will use a global package variable. Instead, use a lexical variable with &quot;my&quot; so that the filehandle is scoped to the current block, and will be automatically closed when it goes out of scope. Built-in bareword filehandles like &quot;STDOUT&quot; and &quot;DATA&quot; are ok.</p>

<pre>  open FH, '&lt;', $filename;     # not ok
  open my $fh, '&lt;', $filename; # ok
</pre>
<p>This policy is similar to the core policy Perl::Critic::Policy::InputOutput::ProhibitBarewordFileHandles, but allows more combinations of built-in bareword handles and filehandle-opening functions such as &quot;pipe&quot; and &quot;socketpair&quot;.</p> <h2>AFFILIATION</h2>
<p>This policy is part of Perl::Critic::Community.</p> <h2>CONFIGURATION</h2>
<p>This policy is not configurable except for the standard options.</p> <h2>AUTHOR</h2>
<p>Dan Book, &quot;dbook@cpan.org&quot;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2015, Dan Book.</p>
<p>This library is free software; you may redistribute it and/or modify it under the terms of the Artistic License version 2.0.</p> <h2>SEE ALSO</h2>
<p>Perl::Critic, bareword::filehandles</p>
