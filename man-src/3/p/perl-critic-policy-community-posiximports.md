---
title: "Perl::Critic::Policy::Community::POSIXImports(3)"
name: "perl-critic-policy-community-posiximports"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-community-posiximports/"
description: "Perl::Critic::Policy::Community::POSIXImports – Don't use POSIX without specifying an import list"
---

<p>Perl::Critic::Policy::Community::POSIXImports – Don't use POSIX without specifying an import list</p> <h2>DESCRIPTION</h2>
<p>The POSIX module imports hundreds of symbols (functions and constants) by default for backwards compatibility reasons. To avoid this, and to assist in finding where functions have been imported from, specify the symbols you want to import explicitly in the &quot;use&quot; statement. Alternatively, specify an empty import list with &quot;use POSIX ()&quot; to avoid importing any symbols, and fully qualify the functions or constants, such as &quot;POSIX::strftime&quot;.</p>

<pre> use POSIX;         # not ok
 use POSIX ();      # ok
 use POSIX 'fcntl'; # ok
 use POSIX qw(O_APPEND O_CREAT O_EXCL O_RDONLY O_RDWR O_WRONLY); # ok
</pre> <h2>AFFILIATION</h2>
<p>This policy is part of Perl::Critic::Community.</p> <h2>CONFIGURATION</h2>
<p>This policy is not configurable except for the standard options.</p> <h2>AUTHOR</h2>
<p>Dan Book, &quot;dbook@cpan.org&quot;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2015, Dan Book.</p>
<p>This library is free software; you may redistribute it and/or modify it under the terms of the Artistic License version 2.0.</p> <h2>SEE ALSO</h2>
<p>Perl::Critic</p>
