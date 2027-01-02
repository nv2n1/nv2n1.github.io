---
title: "Perl::Critic::Policy::Community::OpenArgs(3)"
name: "perl-critic-policy-community-openargs"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-community-openargs/"
description: "Perl::Critic::Policy::Community::OpenArgs – Always use the three-argument form of open"
---

<p>Perl::Critic::Policy::Community::OpenArgs – Always use the three-argument form of open</p> <h2>DESCRIPTION</h2>
<p>The open() function may be called in a two-argument form where the filename is parsed to determine the mode of opening, which may include piping input or output. (In the one-argument form, this filename is retrieved from a global variable, but the same magic is used.) This can lead to vulnerabilities if the filename is retrieved from user input or could begin or end with a special character. The three-argument form specifies the open mode as the second argument, so it is always distinct from the filename.</p>

<pre>  open FILE;                   # not ok
  open my $fh, &quot;&lt;$filename&quot;;   # not ok
  open my $fh, '&lt;', $filename; # ok
</pre>
<p>This policy is similar to the core policy Perl::Critic::Policy::InputOutput::ProhibitTwoArgOpen, but additionally prohibits one-argument opens.</p> <h2>AFFILIATION</h2>
<p>This policy is part of Perl::Critic::Community.</p> <h2>CONFIGURATION</h2>
<p>This policy is not configurable except for the standard options.</p> <h2>AUTHOR</h2>
<p>Dan Book, &quot;dbook@cpan.org&quot;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2015, Dan Book.</p>
<p>This library is free software; you may redistribute it and/or modify it under the terms of the Artistic License version 2.0.</p> <h2>SEE ALSO</h2>
<p>Perl::Critic</p>
