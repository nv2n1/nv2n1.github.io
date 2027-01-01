---
title: "Mojolicious::Commands(3)"
name: "mojolicious-commands"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojolicious-commands/"
description: "Mojolicious::Commands – Command line interface"
---

<p>Mojolicious::Commands – Command line interface</p> <h2>SYNOPSIS</h2>
<pre><code>  Usage: APPLICATION COMMAND [OPTIONS]
    mojo version
    mojo generate lite-app
    ./myapp.pl daemon -m production -l http://*:8080
    ./myapp.pl get /foo
    ./myapp.pl routes -v
  Tip: CGI and PSGI environments can be automatically detected very often and
       work without commands.
  Options (for all commands):
    -h, --help          Get more information on a specific command
        --home &lt;path&gt;   Path to home directory of your application, defaults to
                        the value of MOJO_HOME or auto-detection
    -m, --mode &lt;name&gt;   Operating mode for your application, defaults to the
                        value of MOJO_MODE/PLACK_ENV or "development"</code></pre><h2>DESCRIPTION</h2>
<p>Mojolicious::Commands is the interactive command line interface for the Mojolicious framework. It will automatically detect available commands in the &quot;Mojolicious::Command&quot; and &quot;Mojolicious::Command::Author&quot; namespaces.</p> <h2>COMMANDS</h2>
<p>These commands are available by default.</p> <h3>cgi</h3>
<pre>  $ ./myapp.pl cgi
</pre>
<p>Use Mojolicious::Command::cgi to start application with CGI backend, usually auto detected.</p> <h3>cpanify</h3>
<pre>  $ mojo cpanify -u sri -p secr3t Mojolicious-Plugin-Fun-0.1.tar.gz
</pre>
<p>Use Mojolicious::Command::Author::cpanify for uploading files to CPAN.</p> <h3>daemon</h3>
<pre>  $ ./myapp.pl daemon
</pre>
<p>Use Mojolicious::Command::daemon to start application with standalone HTTP and WebSocket server.</p> <h3>eval</h3>
<pre>  $ ./myapp.pl eval 'say app-&gt;home'
</pre>
<p>Use Mojolicious::Command::eval to run code against application.</p> <h3>generate</h3>
<pre>  $ mojo generate
  $ mojo generate help
  $ ./myapp.pl generate help
</pre>
<p>List available generator commands with short descriptions.</p>

<pre>  $ mojo generate help &lt;generator&gt;
  $ ./myapp.pl generate help &lt;generator&gt;
</pre>
<p>List available options for generator command with short descriptions.</p> <h3>generate app</h3>
<pre>  $ mojo generate app &lt;AppName&gt;
</pre>
<p>Use Mojolicious::Command::Author::generate::app to generate application directory structure for a fully functional Mojolicious application.</p> <h3>generate dockerfile</h3>
<pre>  $ ./myapp.pl generate dockerfile
  $ ./script/my_app generate dockerfile
</pre>
<p>Use Mojolicious::Command::Author::generate::dockerfile to generate &quot;Dockerfile&quot; for application.</p> <h3>generate lite-app</h3>
<pre>  $ mojo generate lite-app
</pre>
<p>Use Mojolicious::Command::Author::generate::lite_app to generate a fully functional Mojolicious::Lite application.</p> <h3>generate makefile</h3>
<pre>  $ mojo generate makefile
  $ ./myapp.pl generate makefile
</pre>
<p>Use Mojolicious::Command::Author::generate::makefile to generate &quot;Makefile.PL&quot; file for application.</p> <h3>generate plugin</h3>
<pre>  $ mojo generate plugin &lt;PluginName&gt;
</pre>
<p>Use Mojolicious::Command::Author::generate::plugin to generate directory structure for a fully functional Mojolicious plugin.</p> <h3>get</h3>
<pre>  $ mojo get https://mojolicious.org
  $ ./myapp.pl get /foo
</pre>
<p>Use Mojolicious::Command::get to perform requests to remote host or local application.</p> <h3>help</h3>
<pre>  $ mojo
  $ mojo help
  $ ./myapp.pl help
</pre>
<p>List available commands with short descriptions.</p>

<pre>  $ mojo help &lt;command&gt;
  $ ./myapp.pl help &lt;command&gt;
</pre>
<p>List available options for the command with short descriptions.</p> <h3>inflate</h3>
<pre>  $ ./myapp.pl inflate
</pre>
<p>Use Mojolicious::Command::Author::inflate to turn templates and static files embedded in the &quot;DATA&quot; sections of your application into real files.</p> <h3>prefork</h3>
<pre>  $ ./myapp.pl prefork
</pre>
<p>Use Mojolicious::Command::prefork to start application with standalone pre-forking HTTP and WebSocket server.</p> <h3>psgi</h3>
<pre>  $ ./myapp.pl psgi
</pre>
<p>Use Mojolicious::Command::psgi to start application with PSGI backend, usually auto detected.</p> <h3>routes</h3>
<pre>  $ ./myapp.pl routes
</pre>
<p>Use Mojolicious::Command::routes to list application routes.</p> <h3>version</h3>
<pre>  $ mojo version
  $ ./myapp.pl version
</pre>
<p>Use Mojolicious::Command::version to show version information for available core and optional modules, very useful for debugging.</p> <h2>ATTRIBUTES</h2>
<p>Mojolicious::Commands inherits all attributes from Mojolicious::Command and implements the following new ones.</p> <h3>hint</h3>
<pre>  my $hint  = $commands-&gt;hint;
  $commands = $commands-&gt;hint('Foo');
</pre>
<p>Short hint shown after listing available commands.</p> <h3>message</h3>
<pre>  my $msg   = $commands-&gt;message;
  $commands = $commands-&gt;message('Hello World!');
</pre>
<p>Short usage message shown before listing available commands.</p> <h3>namespaces</h3>
<pre>  my $namespaces = $commands-&gt;namespaces;
  $commands      = $commands-&gt;namespaces(['MyApp::Command']);
</pre>
<p>Namespaces to load commands from, defaults to &quot;Mojolicious::Command::Author&quot; and &quot;Mojolicious::Command&quot;.</p>

<pre>  # Add another namespace to load commands from
  push @{$commands-&gt;namespaces}, 'MyApp::Command';
</pre> <h2>METHODS</h2>
<p>Mojolicious::Commands inherits all methods from Mojolicious::Command and implements the following new ones.</p> <h3>detect</h3>
<pre>  my $env = $commands-&gt;detect;
</pre>
<p>Try to detect environment, or return &quot;undef&quot; if none could be detected.</p> <h3>run</h3>
<pre>  $commands-&gt;run;
  $commands-&gt;run(@ARGV);
</pre>
<p>Load and run commands. Automatic deployment environment detection can be disabled with the &quot;MOJO_NO_DETECT&quot; environment variable.</p> <h3>start_app</h3>
<pre>  Mojolicious::Commands-&gt;start_app('MyApp');
  Mojolicious::Commands-&gt;start_app(MyApp =&gt; @ARGV);
</pre>
<p>Load application from class and start the command line interface for it. Note that the options &quot;-h&quot;/&quot;--help&quot;, &quot;--home&quot; and &quot;-m&quot;/&quot;--mode&quot;, which are shared by all commands, will be parsed from @ARGV during compile time.</p>

<pre>  # Always start daemon for application
  Mojolicious::Commands-&gt;start_app('MyApp', 'daemon', '-l', 'http://*:8080');
</pre> <h2>SEE ALSO</h2>
<p>Mojolicious, Mojolicious::Guides, &lt;https://mojolicious.org&gt;.</p>
