---
title: "Mojolicious::Command::prefork(3)"
name: "mojolicious-command-prefork"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojolicious-command-prefork/"
description: "Mojolicious::Command::prefork – Pre-fork command"
---

<p>Mojolicious::Command::prefork – Pre-fork command</p> <h2>SYNOPSIS</h2>
<pre><code>  Usage: APPLICATION prefork [OPTIONS]
    ./myapp.pl prefork
    ./myapp.pl prefork -m production -p -l http://*:8080
    ./myapp.pl prefork -l http://127.0.0.1:8080 -l https://[::]:8081
    ./myapp.pl prefork -l 'https://*:443?cert=./server.crt&amp;key=./server.key'
    ./myapp.pl prefork -l http+unix://%2Ftmp%2Fmyapp.sock -w 12
    ./myapp.pl prefork -l http://127.0.0.1:8080 -p 127.0.0.0/8 -p fc00::/7
  Options:
    -a, --accepts &lt;number&gt;               Number of connections for workers to
                                         accept, defaults to 10000
    -b, --backlog &lt;size&gt;                 Listen backlog size, defaults to
                                         SOMAXCONN
    -c, --clients &lt;number&gt;               Maximum number of concurrent
                                         connections, defaults to 1000
    -G, --graceful-timeout &lt;seconds&gt;     Graceful timeout, defaults to 120.
    -I, --heartbeat-interval &lt;seconds&gt;   Heartbeat interval, defaults to 5
    -H, --heartbeat-timeout &lt;seconds&gt;    Heartbeat timeout, defaults to 50
    -h, --help                           Show this summary of available options
        --home &lt;path&gt;                    Path to home directory of your
                                         application, defaults to the value of
                                         MOJO_HOME or auto-detection
    -i, --inactivity-timeout &lt;seconds&gt;   Inactivity timeout, defaults to the
                                         value of MOJO_INACTIVITY_TIMEOUT or 30
    -k, --keep-alive-timeout &lt;seconds&gt;   Keep-alive timeout, defaults to the
                                         value of MOJO_KEEP_ALIVE_TIMEOUT or 5
    -l, --listen &lt;location&gt;              One or more locations you want to
                                         listen on, defaults to the value of
                                         MOJO_LISTEN or "http://*:3000"
    -m, --mode &lt;name&gt;                    Operating mode for your application,
                                         defaults to the value of
                                         MOJO_MODE/PLACK_ENV or "development"
    -P, --pid-file &lt;path&gt;                Path to process id file, defaults to
                                         "prefork.pid" in a temporary directory
    -p, --proxy [&lt;network&gt;]              Activate reverse proxy support,
                                         defaults to the value of
                                         MOJO_REVERSE_PROXY, optionally takes
                                         one or more trusted proxy addresses or
                                         networks
    -r, --requests &lt;number&gt;              Maximum number of requests per
                                         keep-alive connection, defaults to 100
    -s, --spare &lt;number&gt;                 Temporarily spawn up to this number of
                                         additional workers, defaults to 2
    -w, --workers &lt;number&gt;               Number of workers, defaults to 4</code></pre><h2>DESCRIPTION</h2>
<p>Mojolicious::Command::prefork starts applications with the Mojo::Server::Prefork backend.</p>
<p>This is a core command, that means it is always enabled and its code a good example for learning to build new commands, you're welcome to fork it.</p>
<p>See &quot;COMMANDS&quot; in Mojolicious::Commands for a list of commands that are available by default.</p> <h2>ATTRIBUTES</h2>
<p>Mojolicious::Command::prefork inherits all attributes from Mojolicious::Command and implements the following new ones.</p> <h3>description</h3>
<pre>  my $description = $prefork-&gt;description;
  $prefork        = $prefork-&gt;description('Foo');
</pre>
<p>Short description of this command, used for the command list.</p> <h3>usage</h3>
<pre>  my $usage = $prefork-&gt;usage;
  $prefork  = $prefork-&gt;usage('Foo');
</pre>
<p>Usage information for this command, used for the help screen.</p> <h2>METHODS</h2>
<p>Mojolicious::Command::prefork inherits all methods from Mojolicious::Command and implements the following new ones.</p> <h3>build_server</h3>
<pre>  my $server = $daemon-&gt;build_server(@ARGV);
</pre>
<p>Build Mojo::Server::Prefork instance from command line arguments.</p> <h3>run</h3>
<pre>  $prefork-&gt;run(@ARGV);
</pre>
<p>Run this command.</p> <h2>SEE ALSO</h2>
<p>Mojolicious, Mojolicious::Guides, &lt;https://mojolicious.org&gt;.</p>
