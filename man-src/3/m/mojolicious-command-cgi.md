---
title: "Mojolicious::Command::cgi(3)"
name: "mojolicious-command-cgi"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojolicious-command-cgi/"
description: "Mojolicious::Command::cgi – CGI command"
---

<p>Mojolicious::Command::cgi – CGI command</p> <h2>SYNOPSIS</h2>
<pre><code>  Usage: APPLICATION cgi [OPTIONS]
    ./myapp.pl cgi
  Options:
    -h, --help          Show this summary of available options
        --home &lt;path&gt;   Path to home directory of your application, defaults to
                        the value of MOJO_HOME or auto-detection
    -m, --mode &lt;name&gt;   Operating mode for your application, defaults to the
                        value of MOJO_MODE/PLACK_ENV or "development"
        --nph           Enable non-parsed-header mode</code></pre><h2>DESCRIPTION</h2>
<p>Mojolicious::Command::cgi starts applications with the Mojo::Server::CGI backend.</p>
<p>This is a core command, that means it is always enabled and its code a good example for learning to build new commands, you're welcome to fork it.</p>
<p>See &quot;COMMANDS&quot; in Mojolicious::Commands for a list of commands that are available by default.</p> <h2>ATTRIBUTES</h2>
<p>Mojolicious::Command::cgi inherits all attributes from Mojolicious::Command and implements the following new ones.</p> <h3>description</h3>
<pre>  my $description = $cgi-&gt;description;
  $cgi            = $cgi-&gt;description('Foo');
</pre>
<p>Short description of this command, used for the command list.</p> <h3>usage</h3>
<pre>  my $usage = $cgi-&gt;usage;
  $cgi      = $cgi-&gt;usage('Foo');
</pre>
<p>Usage information for this command, used for the help screen.</p> <h2>METHODS</h2>
<p>Mojolicious::Command::cgi inherits all methods from Mojolicious::Command and implements the following new ones.</p> <h3>run</h3>
<pre>  $cgi-&gt;run(@ARGV);
</pre>
<p>Run this command.</p> <h2>SEE ALSO</h2>
<p>Mojolicious, Mojolicious::Guides, &lt;https://mojolicious.org&gt;.</p>
