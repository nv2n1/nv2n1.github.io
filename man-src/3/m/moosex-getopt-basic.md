---
title: "MooseX::Getopt::Basic(3)"
name: "moosex-getopt-basic"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-getopt-basic/"
description: "MooseX::Getopt::Basic – MooseX::Getopt::Basic - role to implement the Getopt::Long functionality"
---

<p>MooseX::Getopt::Basic – MooseX::Getopt::Basic - role to implement the Getopt::Long functionality</p> <h2>VERSION</h2>
<p>version 0.78</p> <h2>SYNOPSIS</h2>
<pre><code>  ## In your class
  package My::App;
  use Moose;
  with 'MooseX::Getopt::Basic';
  has 'out' =&gt; (is =&gt; 'rw', isa =&gt; 'Str', required =&gt; 1);
  has 'in'  =&gt; (is =&gt; 'rw', isa =&gt; 'Str', required =&gt; 1);
  # ... rest of the class here
  ## in your script
  #!/usr/bin/perl
  use My::App;
  my $app = My::App-&gt;new_with_options();
  # ... rest of the script here
  ## on the command line
  % perl my_app_script.pl --in file.input --out file.dump</code></pre><h2>DESCRIPTION</h2>
<p>This is like MooseX::Getopt and can be used instead except that it doesn't make use of Getopt::Long::Descriptive (or &quot;GLD&quot; for short).</p> <h2>METHODS</h2> <h3>new_with_options</h3>
<p>See &quot;new_with_options&quot; in MooseX::Getopt.</p> <h3>process_argv</h3>
<p>See &quot;process_argv&quot; in MooseX::Getopt.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=MooseX-Getopt&gt; (or bug-MooseX-Getopt@rt.cpan.org &lt;mailto:bug-MooseX-Getopt@rt.cpan.org&gt;).</p>
<p>There is also a mailing list available for users of this distribution, at &lt;http://lists.perl.org/list/moose.html&gt;.</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#moose&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#moose&gt;.</p> <h2>AUTHOR</h2>
<p>Stevan Little &lt;stevan@iinteractive.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2007 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
