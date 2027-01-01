---
title: "Plack::Loader(3)"
name: "plack-loader"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plack-loader/"
description: "Plack::Loader – (auto)load Plack Servers"
---

<p>Plack::Loader – (auto)load Plack Servers</p> <h2>SYNOPSIS</h2>
<pre><code>  # auto-select server backends based on env vars
  use Plack::Loader;
  Plack::Loader-&gt;auto(%args)-&gt;run($app);
  # specify the implementation with a name
  Plack::Loader-&gt;load('FCGI', %args)-&gt;run($app);</code></pre><h2>DESCRIPTION</h2>
<p>Plack::Loader is a factory class to load one of Plack::Handler subclasses based on the environment.</p> <h2>AUTOLOADING</h2>
<p>&quot;Plack::Loader-&gt;auto(%args)&quot; will autoload the most correct server implementation by guessing from environment variables and Perl INC hashes.</p>
<dl> 
<dt>PLACK_SERVER</dt> 
<dd> <pre>  env PLACK_SERVER=AnyEvent ...
    </pre> <p>Plack users can specify the specific implementation they want to load using the &quot;PLACK_SERVER&quot; environment variable.</p> </dd> 
<dt>PHP_FCGI_CHILDREN, GATEWAY_INTERFACE</dt> 
<dd>If there's one of FastCGI or CGI specific environment variables set, use the corresponding server implementation.</dd> 
<dt>%INC</dt> 
<dd>If one of AnyEvent, Coro or POE is loaded, the relevant server implementation such as Twiggy, Corona or POE::Component::Server::PSGI will be loaded, if they're available.</dd>
</dl>
