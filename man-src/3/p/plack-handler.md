---
title: "Plack::Handler(3)"
name: "plack-handler"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plack-handler/"
description: "Plack::Handler – Connects PSGI applications and Web servers"
---

<p>Plack::Handler – Connects PSGI applications and Web servers</p> <h2>SYNOPSIS</h2>
<pre><code>  package Plack::Handler::AwesomeWebServer;
  sub new {
      my($class, %opt) = @_;
      ...
      return $self;
  }
  sub run {
      my($self, $app) = @_;
      # launch the AwesomeWebServer and run $app in the loop
  }
  # then from command line
  plackup -s AwesomeWebServer -a app.psgi</code></pre><h2>DESCRIPTION</h2>
<p>Plack::Handler defines an adapter (connector) interface to adapt plackup and Plack::Runner to various PSGI web servers, such as Apache2 for mod_perl and Standalone for HTTP::Server::PSGI.</p>
<p>It is an empty class, and as long as they implement the methods defined as an Server adapter interface, they do not need to inherit Plack::Handler.</p>
<p>If you write a new handler for existing web servers, I recommend you to include the full name of the server module after <i>Plack::Handler</i> prefix, like Plack::Handler::Net::Server::Coro if you write a handler for Net::Server::Coro. That way you'll be using plackup command line option like:</p>

<pre>  plackup -s Net::Server::Coro
</pre>
<p>that makes it easy to figure out which web server you're going to use.</p> <h2>METHODS</h2>
<dl> 
<dt>new</dt> 
<dd> <pre>  $server = FooBarServer-&gt;new(%args);
    </pre> <p>Creates a new adapter object. <i>%args</i><i></i> can take arbitrary parameters to configure server environments but common parameters are:</p> </dd>
</dl> <dl> 
<dt>port</dt> 
<dd>Port number the server listens to.</dd> 
<dt>host</dt> 
<dd>Address the server listens to. Set to undef to listen any interface.</dd>
</dl> 
<dl> 
<dt>run</dt> 
<dd> <pre>  $server-&gt;run($app);
    </pre> <p>Starts the server process and when a request comes in, run the PSGI application passed in $app in the loop.</p> </dd> 
<dt>register_service</dt> 
<dd> <pre>  $server-&gt;register_service($app);
    </pre> <p>Optional interface if your server should run in parallel with other event loop, particularly AnyEvent. This is the same as &quot;run&quot; but doesn't run the main loop.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>rackup</p>
