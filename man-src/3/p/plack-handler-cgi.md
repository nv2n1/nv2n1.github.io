---
title: "Plack::Handler::CGI(3)"
name: "plack-handler-cgi"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plack-handler-cgi/"
description: "Plack::Handler::CGI – CGI handler for Plack"
---

<p>Plack::Handler::CGI – CGI handler for Plack</p> <h2>SYNOPSIS</h2>
<p>Want to run PSGI application as a CGI script? Rename .psgi to .cgi and change the shebang line like:</p><pre><code>  #!/usr/bin/env plackup
  # rest of the file can be the same as other .psgi file</code></pre><p>You can alternatively create a .cgi file that contains something like:</p><pre><code>  #!/usr/bin/perl
  use Plack::Loader;
  my $app = Plack::Util::load_psgi("/path/to/app.psgi");
  Plack::Loader-&gt;auto-&gt;run($app);</code></pre><p>This will auto-recognize the CGI environment variable to load this class.</p><p>If you really want to explicitly load the CGI handler, you can. For instance you might do this when you want to embed a PSGI application server built into CGI-compatible perl-based web server:</p><pre><code>  use Plack::Handler::CGI;
  Plack::Handler::CGI-&gt;new-&gt;run($app);</code></pre><h2>DESCRIPTION</h2>
<p>This is a handler module to run any PSGI application as a CGI script.</p> <h2>UTILITY METHODS</h2> <h3><b>setup_env()</b></h3>
<pre>  my $env = Plack::Handler::CGI-&gt;setup_env();
  my $env = Plack::Handler::CGI-&gt;setup_env(\%override_env);
</pre>
<p>Sets up the PSGI environment hash for a CGI request from %ENV&gt; and returns it. You can provide a hashref of key/value pairs to override the defaults if you would like.</p> <h2>SEE ALSO</h2>
<p>Plack</p>
