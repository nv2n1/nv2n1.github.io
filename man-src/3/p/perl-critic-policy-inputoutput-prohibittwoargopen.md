---
title: "Perl::Critic::Policy::InputOutput::ProhibitTwoArgOpen(3)"
name: "perl-critic-policy-inputoutput-prohibittwoargopen"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-inputoutput-prohibittwoargopen/"
description: "Perl::Critic::Policy::InputOutput::ProhibitTwoArgOpen – Write \"open $fh, q{<}, $filename;\" instead of \"open $fh, \"<$filename\";\"."
---

<p>Perl::Critic::Policy::InputOutput::ProhibitTwoArgOpen – Write &quot;open $fh, q{&lt;}, $filename;&quot; instead of &quot;open $fh, &quot;&lt;$filename&quot;;&quot;.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>The three-argument form of &quot;open&quot; (introduced in Perl 5.6) prevents subtle bugs that occur when the filename starts with funny characters like '&gt;' or '&lt;'. The IO::File module provides a nice object-oriented interface to filehandles, which I think is more elegant anyway.</p>

<pre>  open( $fh, '&gt;output.txt' );          # not ok
  open( $fh, q{&gt;}, 'output.txt' );     # ok
  use IO::File;
  my $fh = IO::File-&gt;new( 'output.txt', q{&gt;} ); # even better!
</pre>
<p>It's also more explicitly clear to define the input mode of the file, as in the difference between these two:</p>

<pre>  open( $fh, 'foo.txt' );       # BAD: Reader must think what default mode is
  open( $fh, '&lt;', 'foo.txt' );  # GOOD: Reader can see open mode
</pre>
<p>There is also a one-argument form of &quot;open&quot; which retrieves the expression to open from the global variable with the same name as the handle, but this has the same problems as the two-argument form, and adds in more ambiguity.</p>

<pre>  our $FH = '&lt;foo.txt';
  open( FH ); # not ok
</pre>
<p>This policy will not complain if the file explicitly states that it is compatible with a version of perl prior to 5.6 via an include statement, e.g. by having &quot;require 5.005&quot; in it.</p> <h2>CONFIGURATION</h2>
<p>This Policy is not configurable except for the standard options.</p> <h2>NOTES</h2>
<p>There is one case in which you are forced to use the two-argument form of open: when doing a safe pipe open, as described in perlipc.</p> <h2>SEE ALSO</h2>
<p>IO::Handle</p>
<p>IO::File</p> <h2>AUTHOR</h2>
<p>Jeffrey Ryan Thalhammer &lt;jeff@imaginative-software.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2005-2021 Imaginative Software Systems. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
