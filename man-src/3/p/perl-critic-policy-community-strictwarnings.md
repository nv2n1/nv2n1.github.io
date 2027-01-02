---
title: "Perl::Critic::Policy::Community::StrictWarnings(3)"
name: "perl-critic-policy-community-strictwarnings"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-community-strictwarnings/"
description: "Perl::Critic::Policy::Community::StrictWarnings – Always use strict and warnings, or a module that imports these"
---

<p>Perl::Critic::Policy::Community::StrictWarnings – Always use strict and warnings, or a module that imports these</p> <h2>DESCRIPTION</h2>
<p>The strict and warnings pragmas help avoid many common pitfalls such as misspellings, scoping issues, and performing operations on undefined values. Warnings can also alert you to deprecated or experimental functionality. The pragmas may either be explicitly imported with &quot;use&quot;, or indirectly through a number of importer modules such as Moose or strictures. strict is also enabled automatically with a &quot;use&quot; declaration of perl version 5.12 or higher, as is warnings with a &quot;use&quot; declaration of 5.36 or higher.</p>

<pre>  use strict;
  use warnings;
  use Moose;
  use 5.012;
  use warnings;
  use 5.036;
</pre>
<p>This policy is similar to the core policies Perl::Critic::Policy::TestingAndDebugging::RequireUseStrict and Perl::Critic::Policy::TestingAndDebugging::RequireUseWarnings, but combines them into one policy in the &quot;community&quot; theme. The default modules recognized as importing strict and warnings are defined by the same constants as the core policies, &quot;@STRICT_EQUIVALENT_MODULES&quot; in Perl::Critic::Utils::Constants. To define additional modules, see &quot;CONFIGURATION&quot;.</p> <h2>AFFILIATION</h2>
<p>This policy is part of Perl::Critic::Community.</p> <h2>CONFIGURATION</h2>
<p>This policy can be configured to recognize additional modules as importers of strict and warnings, by putting an entry in a &quot;.perlcriticrc&quot; file like this:</p>

<pre>  [Community::StrictWarnings]
  extra_importers = MyApp::Class MyApp::Role
</pre> <h2>AUTHOR</h2>
<p>Dan Book, &quot;dbook@cpan.org&quot;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2015, Dan Book.</p>
<p>This library is free software; you may redistribute it and/or modify it under the terms of the Artistic License version 2.0.</p> <h2>SEE ALSO</h2>
<p>Perl::Critic</p>
