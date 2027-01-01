---
title: "MooseX::Getopt::GLD(3)"
name: "moosex-getopt-gld"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-getopt-gld/"
description: "MooseX::Getopt::GLD – A Moose role for processing command line options with Getopt::Long::Descriptive"
---

<p>MooseX::Getopt::GLD – A Moose role for processing command line options with Getopt::Long::Descriptive</p> <h2>VERSION</h2>
<p>version 0.78</p> <h2>SYNOPSIS</h2>
<pre><code>  ## In your class
  package My::App;
  use Moose;
  with 'MooseX::Getopt::GLD';
  # or
  with 'MooseX::Getopt::GLD' =&gt; { getopt_conf =&gt; [ 'pass_through', ... ] };
  has 'out' =&gt; (is =&gt; 'rw', isa =&gt; 'Str', required =&gt; 1);
  has 'in'  =&gt; (is =&gt; 'rw', isa =&gt; 'Str', required =&gt; 1);
  # ... rest of the class here
  ## in your script
  #!/usr/bin/perl
  use My::App;
  my $app = My::App-&gt;new_with_options();
  # ... rest of the script here
  ## on the command line
  % perl my_app_script.pl -in file.input -out file.dump</code></pre><h2>OPTIONS</h2>
<p>This role is a parameterized role. It accepts one configuration parameter, &quot;getopt_conf&quot;. This parameter is an ArrayRef of strings, which are Getopt::Long configuration options (see &quot;Configuring Getopt::Long&quot; in Getopt::Long)</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=MooseX-Getopt&gt; (or bug-MooseX-Getopt@rt.cpan.org &lt;mailto:bug-MooseX-Getopt@rt.cpan.org&gt;).</p>
<p>There is also a mailing list available for users of this distribution, at &lt;http://lists.perl.org/list/moose.html&gt;.</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#moose&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#moose&gt;.</p> <h2>AUTHOR</h2>
<p>Stevan Little &lt;stevan@iinteractive.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2007 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
