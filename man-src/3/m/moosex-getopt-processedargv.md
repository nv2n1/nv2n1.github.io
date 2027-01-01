---
title: "MooseX::Getopt::ProcessedArgv(3)"
name: "moosex-getopt-processedargv"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-getopt-processedargv/"
description: "MooseX::Getopt::ProcessedArgv – MooseX::Getopt::ProcessedArgv - Class containing the results of process_argv"
---

<p>MooseX::Getopt::ProcessedArgv – MooseX::Getopt::ProcessedArgv - Class containing the results of process_argv</p> <h2>VERSION</h2>
<p>version 0.78</p> <h2>SYNOPSIS</h2>
<pre><code>  use My::App;
  my $pa = My::App-&gt;process_argv(@params);
  my $argv_copy          = $pa-&gt;argv_copy();
  my $extra_argv         = $pa-&gt;extra_argv();
  my $usage              = $pa-&gt;usage();
  my $constructor_params = $pa-&gt;constructor_params();
  my $cli_params         = $pa-&gt;cli_params();</code></pre><h2>DESCRIPTION</h2>
<p>This object contains the result of a &quot;process_argv&quot; in MooseX::Getopt call. It contains all the information that &quot;new_with_options&quot; in MooseX::Getopt uses when calling new.</p> <h2>METHODS</h2> <h3>argv_copy</h3>
<p>Reference to a copy of the original @ARGV array as it originally existed at the time of &quot;new_with_options&quot;.</p> <h3>extra_arg</h3>
<p>Arrayref of leftover @ARGV elements that Getopt::Long did not parse.</p> <h3>usage</h3>
<p>Contains the Getopt::Long::Descriptive::Usage object (if Getopt::Long::Descriptive is used).</p> <h3>constructor_params</h3>
<p>Parameters passed to process_argv.</p> <h3>cli_param</h3>
<p>Command-line parameters parsed out of @ARGV.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=MooseX-Getopt&gt; (or bug-MooseX-Getopt@rt.cpan.org &lt;mailto:bug-MooseX-Getopt@rt.cpan.org&gt;).</p>
<p>There is also a mailing list available for users of this distribution, at &lt;http://lists.perl.org/list/moose.html&gt;.</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#moose&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#moose&gt;.</p> <h2>AUTHOR</h2>
<p>Stevan Little &lt;stevan@iinteractive.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2007 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
