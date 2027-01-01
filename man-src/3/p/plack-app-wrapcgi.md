---
title: "Plack::App::WrapCGI(3)"
name: "plack-app-wrapcgi"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plack-app-wrapcgi/"
description: "Plack::App::WrapCGI – Compiles a CGI script as PSGI application"
---

<p>Plack::App::WrapCGI – Compiles a CGI script as PSGI application</p> <h2>SYNOPSIS</h2>
<pre><code>  use Plack::App::WrapCGI;
  my $app = Plack::App::WrapCGI-&gt;new(script =&gt; "/path/to/script.pl")-&gt;to_app;
  # if you want to execute as a real CGI script
  my $app = Plack::App::WrapCGI-&gt;new(script =&gt; "/path/to/script.rb", execute =&gt; 1)-&gt;to_app;</code></pre><h2>DESCRIPTION</h2>
<p>Plack::App::WrapCGI compiles a CGI script into a PSGI application using CGI::Compile and CGI::Emulate::PSGI, and runs it with any PSGI server as a PSGI application.</p>
<p>See also Plack::App::CGIBin if you have a directory that contains a lot of CGI scripts and serve them like Apache's mod_cgi.</p> <h2>METHODS</h2>
<dl> 
<dt>new</dt> 
<dd> <pre>  my $app = Plack::App::WrapCGI-&gt;new(%args);
    </pre> <p>Creates a new PSGI application using the given script. <i>%args</i><i></i> has two parameters:</p> </dd>
</dl> <dl> 
<dt>script</dt> 
<dd>The path to a CGI-style program. This is a required parameter.</dd> 
<dt>execute</dt> 
<dd>An optional parameter. When set to a true value, this app will run the script with a CGI-style &quot;fork&quot;/&quot;exec&quot; model. Note that you may run programs written in other languages with this approach.</dd>
</dl>  <h2>AUTHOR</h2>
<p>Tatsuhiko Miyagawa</p> <h2>SEE ALSO</h2>
<p>Plack::App::CGIBin</p>
