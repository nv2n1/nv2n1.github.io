---
title: "Plack(3)"
name: "plack"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plack/"
description: "Plack – Perl Superglue for Web frameworks and Web Servers (PSGI toolkit)"
---

<p>Plack – Perl Superglue for Web frameworks and Web Servers (PSGI toolkit)</p> <h2>DESCRIPTION</h2>
<p>Plack is a set of tools for using the PSGI stack. It contains middleware components, a reference server and utilities for Web application frameworks. Plack is like Ruby's Rack or Python's Paste for WSGI.</p>
<p>See PSGI for the PSGI specification and PSGI::FAQ to know what PSGI and Plack are and why we need them.</p> <h2>MODULES AND UTILITIES</h2> <h3>Plack::Handler</h3>
<p>Plack::Handler and its subclasses contains adapters for web servers. We have adapters for the built-in standalone web server HTTP::Server::PSGI, CGI, FCGI, Apache1, Apache2 and HTTP::Server::Simple included in the core Plack distribution.</p>
<p>There are also many HTTP server implementations on CPAN that have Plack handlers.</p>
<p>See Plack::Handler when writing your own adapters.</p> <h3>Plack::Loader</h3>
<p>Plack::Loader is a loader to load one Plack::Handler adapter and run a PSGI application code reference with it.</p> <h3>Plack::Util</h3>
<p>Plack::Util contains a lot of utility functions for server implementors as well as middleware authors.</p> <h3>.psgi files</h3>
<p>A PSGI application is a code reference but it's not easy to pass code reference via the command line or configuration files, so Plack uses a convention that you need a file named &quot;app.psgi&quot; or similar, which would be loaded (via perl's core function &quot;do&quot;) to return the PSGI application code reference.</p>

<pre>  # Hello.psgi
  my $app = sub {
      my $env = shift;
      # ...
      return [ $status, $headers, $body ];
  };
</pre>
<p>If you use a web framework, chances are that they provide a helper utility to automatically generate these &quot;.psgi&quot; files for you, such as:</p>

<pre>  # MyApp.psgi
  use MyApp;
  my $app = sub { MyApp-&gt;run_psgi(@_) };
</pre>
<p>It's important that the return value of &quot;.psgi&quot; file is the code reference. See &quot;eg/dot-psgi&quot; directory for more examples of &quot;.psgi&quot; files.</p> <h3>plackup, Plack::Runner</h3>
<p>plackup is a command line launcher to run PSGI applications from command line using Plack::Loader to load PSGI backends. It can be used to run standalone servers and FastCGI daemon processes. Other server backends like Apache2 needs a separate configuration but &quot;.psgi&quot; application file can still be the same.</p>
<p>If you want to write your own frontend that replaces, or adds functionalities to plackup, take a look at the Plack::Runner module.</p> <h3>Plack::Middleware</h3>
<p>PSGI middleware is a PSGI application that wraps an existing PSGI application and plays both side of application and servers. From the servers the wrapped code reference still looks like and behaves exactly the same as PSGI applications.</p>
<p>Plack::Middleware gives you an easy way to wrap PSGI applications with a clean API, and compatibility with Plack::Builder DSL.</p> <h3>Plack::Builder</h3>
<p>Plack::Builder gives you a DSL that you can enable Middleware in &quot;.psgi&quot; files to wrap existent PSGI applications.</p> <h3>Plack::Request, Plack::Response</h3>
<p>Plack::Request gives you a nice wrapper API around PSGI $env hash to get headers, cookies and query parameters much like Apache::Request in mod_perl.</p>
<p>Plack::Response does the same to construct the response array reference.</p> <h3>Plack::Test</h3>
<p>Plack::Test is a unified interface to test your PSGI application using standard HTTP::Request and HTTP::Response pair with simple callbacks.</p> <h3>Plack::Test::Suite</h3>
<p>Plack::Test::Suite is a test suite to test a new PSGI server backend.</p> <h2>CONTRIBUTING</h2> <h3>Patches and Bug Fixes</h3>
<p>Small patches and bug fixes can be either submitted via nopaste on IRC &lt;irc://irc.perl.org/#plack&gt; or the github issue tracker &lt;http://github.com/plack/Plack/issues&gt;. Forking on github &lt;http://github.com/plack/Plack&gt; is another good way if you intend to make larger fixes.</p>
<p>See also &lt;http://contributing.appspot.com/plack&gt; when you think this document is terribly outdated.</p> <h3>Module Namespaces</h3>
<p>Modules added to the Plack:: sub-namespaces should be reasonably generic components which are useful as building blocks and not just simply using Plack.</p>
<p>Middleware authors are free to use the Plack::Middleware:: namespace for their middleware components. Middleware must be written in the pipeline style such that they can chained together with other middleware components. The Plack::Middleware:: modules in the core distribution are good examples of such modules. It is recommended that you inherit from Plack::Middleware for these types of modules.</p>
<p>Not all middleware components are wrappers, but instead are more like endpoints in a middleware chain. These types of components should use the Plack::App:: namespace. Again, look in the core modules to see excellent examples of these (Plack::App::File, Plack::App::Directory, etc.). It is recommended that you inherit from Plack::Component for these types of modules.</p>
<p><b>DO NOT USE</b> Plack:: namespace to build a new web application or a framework. It's like naming your application under CGI:: namespace if it's supposed to run on CGI and that is a really bad choice and would confuse people badly.</p> <h2>AUTHOR</h2>
<p>Tatsuhiko Miyagawa</p> <h2>COPYRIGHT</h2>
<p>The following copyright notice applies to all the files provided in this distribution, including binary files, unless explicitly noted otherwise.</p>
<p>Copyright 2009-2013 Tatsuhiko Miyagawa</p> <h2>CORE DEVELOPERS</h2>
<p>Tatsuhiko Miyagawa (miyagawa)</p>
<p>Tokuhiro Matsuno (tokuhirom)</p>
<p>Jesse Luehrs (doy)</p>
<p>Tomas Doran (bobtfish)</p>
<p>Graham Knop (haarg)</p> <h2>CONTRIBUTORS</h2>
<p>Yuval Kogman (nothingmuch)</p>
<p>Kazuhiro Osawa (Yappo)</p>
<p>Kazuho Oku</p>
<p>Florian Ragwitz (rafl)</p>
<p>Chia-liang Kao (clkao)</p>
<p>Masahiro Honma (hiratara)</p>
<p>Daisuke Murase (typester)</p>
<p>John Beppu</p>
<p>Matt S Trout (mst)</p>
<p>Shawn M Moore (Sartak)</p>
<p>Stevan Little</p>
<p>Hans Dieter Pearcey (confound)</p>
<p>mala</p>
<p>Mark Stosberg</p>
<p>Aaron Trevena</p> <h2>SEE ALSO</h2>
<p>The PSGI specification upon which Plack is based.</p>
<p>&lt;http://plackperl.org/&gt;</p>
<p>The Plack wiki: &lt;https://github.com/plack/Plack/wiki&gt;</p>
<p>The Plack FAQ: &lt;https://github.com/plack/Plack/wiki/Faq&gt;</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
