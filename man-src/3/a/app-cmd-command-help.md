---
title: "App::Cmd::Command::help(3)"
name: "app-cmd-command-help"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-cmd-command-help/"
description: "App::Cmd::Command::help – display a command's help screen"
---

<p>App::Cmd::Command::help – display a command's help screen</p> <h2>VERSION</h2>
<p>version 0.340</p> <h2>DESCRIPTION</h2>
<p>This command will either list all of the application commands and their abstracts, or display the usage screen for a subcommand with its description.</p> <h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>USAGE</h2>
<p>The help text is generated from three sources:</p>
<ul> <li>The &quot;usage_desc&quot; method</li> <li>The &quot;description&quot; method</li> <li>The &quot;opt_spec&quot; data structure</li>
</ul>
<p>The &quot;usage_desc&quot; method provides the opening usage line, following the specification described in Getopt::Long::Descriptive. In some cases, the default &quot;usage_desc&quot; in App::Cmd::Command may be sufficient and you will only need to override it to provide additional command line usage information.</p>
<p>The &quot;opt_spec&quot; data structure is used with Getopt::Long::Descriptive to generate the description of the options.</p>
<p>Subcommand classes should override the &quot;discription&quot; method to provide additional information that is prepended before the option descriptions.</p>
<p>For example, consider the following subcommand module:</p>

<pre>  package YourApp::Command::initialize;
  # This is the default from App::Cmd::Command
  sub usage_desc {
    my ($self) = @_;
    my $desc = $self-&gt;SUPER::usage_desc; # &quot;%c COMMAND %o&quot;
    return &quot;$desc [DIRECTORY]&quot;;
  }
  sub description {
    return &quot;The initialize command prepares the application...&quot;;
  }
  sub opt_spec {
    return (
      [ &quot;skip-refs|R&quot;,  &quot;skip reference checks during init&quot;, ],
      [ &quot;values|v=s@&quot;,  &quot;starting values&quot;, { default =&gt; [ 0, 1, 3 ] } ],
    );
  }
  ...
</pre>
<p>That module would generate help output like this:</p>

<pre>  $ yourapp help initialize
  yourapp initialize [-Rv] [long options...] [DIRECTORY]
  The initialize command prepares the application...
        --help            This usage screen
        -R --skip-refs    skip reference checks during init
        -v --values       starting values
</pre> <h2>AUTHOR</h2>
<p>Ricardo Signes &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Ricardo Signes.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
