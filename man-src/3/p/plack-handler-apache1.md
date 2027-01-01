---
title: "Plack::Handler::Apache1(3)"
name: "plack-handler-apache1"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plack-handler-apache1/"
description: "Plack::Handler::Apache1 – Apache 1.3.x mod_perl handlers to run PSGI application"
---

<p>Plack::Handler::Apache1 – Apache 1.3.x mod_perl handlers to run PSGI application</p> <h2>SYNOPSIS</h2>
<pre><code>  &lt;Location /&gt;
  SetHandler perl-script
  PerlHandler Plack::Handler::Apache1
  PerlSetVar psgi_app /path/to/app.psgi
  &lt;/Location&gt;
  &lt;Perl&gt;
  use Plack::Handler::Apache1;
  Plack::Handler::Apache1-&gt;preload("/path/to/app.psgi");
  &lt;/Perl&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This is a mod_perl handler module to run any PSGI application with mod_perl on Apache 1.3.x.</p>
<p>If you want to run PSGI applications <i>behind</i> Apache instead of using mod_perl, see Plack::Handler::FCGI to run with FastCGI, or use standalone HTTP servers such as Starman or Starlet proxied with mod_proxy.</p> <h2>AUTHOR</h2>
<p>Aaron Trevena</p>
<p>Tatsuhiko Miyagawa</p> <h2>SEE ALSO</h2>
<p>Plack</p>
