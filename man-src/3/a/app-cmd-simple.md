---
title: "App::Cmd::Simple(3)"
name: "app-cmd-simple"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-cmd-simple/"
description: "App::Cmd::Simple – a helper for building one-command App::Cmd applications"
---

<p>App::Cmd::Simple – a helper for building one-command App::Cmd applications</p> <h2>VERSION</h2>
<p>version 0.340</p> <h2>SYNOPSIS</h2>
<p>in simplecmd:</p><pre><code>  use YourApp::Cmd;
  Your::Cmd-&gt;run;</code></pre><p>in YourApp/Cmd.pm:</p><pre><code>  package YourApp::Cmd 0.01;
  use parent qw(App::Cmd::Simple);
  sub opt_spec {
    return (
      [ "blortex|X",  "use the blortex algorithm" ],
      [ "recheck|r",  "recheck all results"       ],
    );
  }
  sub validate_args {
    my ($self, $opt, $args) = @_;
    # no args allowed but options!
    $self-&gt;usage_error("No args allowed") if @$args;
  }
  sub execute {
    my ($self, $opt, $args) = @_;
    my $result = $opt-&gt;{blortex} ? blortex() : blort();
    recheck($result) if $opt-&gt;{recheck};
    print $result;
  }</code></pre><p>and, finally, at the command line:</p><pre><code>  knight!rjbs$ simplecmd --recheck
  All blorts successful.</code></pre><h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>SUBCLASSING</h2>
<p>When writing a subclass of App::Cmd:Simple, there are only a few methods that you might want to implement. They behave just like the same-named methods in App::Cmd.</p> <h3>opt_spec</h3>
<p>This method should be overridden to provide option specifications. (This is list of arguments passed to &quot;describe_options&quot; from Getopt::Long::Descriptive, after the first.)</p>
<p>If not overridden, it returns an empty list.</p> <h3>usage_desc</h3>
<p>This method should be overridden to provide the top level usage line. It's a one-line summary of how the command is to be invoked, and should be given in the format used for the $usage_desc parameter to &quot;describe_options&quot; in Getopt::Long::Descriptive.</p>
<p>If not overridden, it returns something that prints out like:</p>

<pre>  yourapp [-?h] [long options...]
</pre> <h3>validate_args</h3>
<pre>  $cmd-&gt;validate_args(\%opt, \@args);
</pre>
<p>This method is passed a hashref of command line options (as processed by Getopt::Long::Descriptive) and an arrayref of leftover arguments. It may throw an exception (preferably by calling &quot;usage_error&quot;) if they are invalid, or it may do nothing to allow processing to continue.</p> <h3>execute</h3>
<pre>  Your::App::Cmd::Simple-&gt;execute(\%opt, \@args);
</pre>
<p>This method does whatever it is the command should do! It is passed a hash reference of the parsed command-line options and an array reference of left over arguments.</p> <h2>WARNINGS</h2>
<p><b>This should be considered experimental!</b> Although it is probably not going to change much, don't build your business model around it yet, okay?</p>
<p>App::Cmd::Simple is not rich in black magic, but it does do some somewhat gnarly things to make an App::Cmd::Simple look as much like an App::Cmd::Command as possible. This means that you can't deviate too much from the sort of thing shown in the synopsis as you might like. If you're doing something other than writing a fairly simple command, and you want to screw around with the App::Cmd-iness of your program, Simple might not be the best choice.</p>
<p><b>One specific warning...</b> if you are writing a program with the App::Cmd::Simple class embedded in it, you <b>must</b> call import on the class. That's how things work. You can just do this:</p>

<pre>  YourApp::Cmd-&gt;import-&gt;run;
</pre> <h2>AUTHOR</h2>
<p>Ricardo Signes &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Ricardo Signes.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
