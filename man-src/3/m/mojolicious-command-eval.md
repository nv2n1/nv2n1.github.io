---
title: "Mojolicious::Command::eval(3)"
name: "mojolicious-command-eval"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojolicious-command-eval/"
description: "Mojolicious::Command::eval – Eval command"
---

<p>Mojolicious::Command::eval – Eval command</p> <h2>SYNOPSIS</h2>
<pre><code>  Usage: APPLICATION eval [OPTIONS] CODE
    ./myapp.pl eval 'say app-&gt;ua-&gt;get("/")-&gt;result-&gt;body'
    ./myapp.pl eval 'say for sort keys %{app-&gt;renderer-&gt;helpers}'
    ./myapp.pl eval -v 'app-&gt;home'
    ./myapp.pl eval -V 'app-&gt;renderer-&gt;paths'
  Options:
    -h, --help          Show this summary of available options
        --home &lt;path&gt;   Path to home directory of your application, defaults to
                        the value of MOJO_HOME or auto-detection
    -m, --mode &lt;name&gt;   Operating mode for your application, defaults to the
                        value of MOJO_MODE/PLACK_ENV or "development"
    -v, --verbose       Print return value to STDOUT
    -V                  Print returned data structure to STDOUT</code></pre><h2>DESCRIPTION</h2>
<p>Mojolicious::Command::eval runs code against applications. If the result is a promise (then-able), it will wait until the promise is fulfilled or rejected and the result is returned.</p>
<p>This is a core command, that means it is always enabled and its code a good example for learning to build new commands, you're welcome to fork it.</p>
<p>See &quot;COMMANDS&quot; in Mojolicious::Commands for a list of commands that are available by default.</p> <h2>ATTRIBUTES</h2>
<p>Mojolicious::Command::eval inherits all attributes from Mojolicious::Command and implements the following new ones.</p> <h3>description</h3>
<pre>  my $description = $eval-&gt;description;
  $eval           = $eval-&gt;description('Foo');
</pre>
<p>Short description of this command, used for the command list.</p> <h3>usage</h3>
<pre>  my $usage = $eval-&gt;usage;
  $eval     = $eval-&gt;usage('Foo');
</pre>
<p>Usage information for this command, used for the help screen.</p> <h2>METHODS</h2>
<p>Mojolicious::Command::eval inherits all methods from Mojolicious::Command and implements the following new ones.</p> <h3>run</h3>
<pre>  $eval-&gt;run(@ARGV);
</pre>
<p>Run this command.</p> <h2>SEE ALSO</h2>
<p>Mojolicious, Mojolicious::Guides, &lt;https://mojolicious.org&gt;.</p>
