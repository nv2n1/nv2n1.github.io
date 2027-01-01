---
title: "Plack::App::CGIBin(3)"
name: "plack-app-cgibin"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plack-app-cgibin/"
description: "Plack::App::CGIBin – cgi-bin replacement for Plack servers"
---

<p>Plack::App::CGIBin – cgi-bin replacement for Plack servers</p> <h2>SYNOPSIS</h2>
<pre><code>  use Plack::App::CGIBin;
  use Plack::Builder;
  my $app = Plack::App::CGIBin-&gt;new(root =&gt; "/path/to/cgi-bin")-&gt;to_app;
  builder {
      mount "/cgi-bin" =&gt; $app;
  };
  # Or from the command line
  plackup -MPlack::App::CGIBin -e 'Plack::App::CGIBin-&gt;new(root =&gt; "/path/to/cgi-bin")-&gt;to_app'</code></pre><h2>DESCRIPTION</h2>
<p>Plack::App::CGIBin allows you to load CGI scripts from a directory and convert them into a PSGI application.</p>
<p>This would give you the extreme easiness when you have bunch of old CGI scripts that is loaded using <i>cgi-bin</i> of Apache web server.</p> <h2>HOW IT WORKS</h2>
<p>This application checks if a given file path is a perl script and if so, uses CGI::Compile to compile a CGI script into a sub (like ModPerl::Registry) and then run it as a persistent application using CGI::Emulate::PSGI.</p>
<p>If the given file is not a perl script, it executes the script just like a normal CGI script with fork &amp; exec. This is like a normal web server mode and no performance benefit is achieved.</p>
<p>The default mechanism to determine if a given file is a Perl script is as follows:</p>
<ul> <li>Check if the filename ends with &quot;.pl&quot;. If yes, it is a Perl script.</li> <li>Open the file and see if the shebang (first line of the file) contains the word &quot;perl&quot; (like &quot;#!/usr/bin/perl&quot;). If yes, it is a Perl script.</li>
</ul>
<p>You can customize this behavior by passing &quot;exec_cb&quot; callback, which takes a file path to its first argument.</p>
<p>For example, if your perl-based CGI script uses lots of global variables and such and are not ready to run on a persistent environment, you can do:</p>

<pre>  my $app = Plack::App::CGIBin-&gt;new(
      root =&gt; &quot;/path/to/cgi-bin&quot;,
      exec_cb =&gt; sub { 1 },
  )-&gt;to_app;
</pre>
<p>to always force the execute option for any files.</p> <h2>AUTHOR</h2>
<p>Tatsuhiko Miyagawa</p> <h2>SEE ALSO</h2>
<p>Plack::App::File CGI::Emulate::PSGI CGI::Compile Plack::App::WrapCGI</p>
<p>See also Plack::App::WrapCGI if you compile one CGI script into a PSGI application without serving CGI scripts from a directory, to remove overhead of filesystem lookups, etc.</p>
