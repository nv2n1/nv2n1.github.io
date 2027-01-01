---
title: "Plack::Loader::Delayed(3)"
name: "plack-loader-delayed"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plack-loader-delayed/"
description: "Plack::Loader::Delayed – Delay the loading of .psgi until the first run"
---

<p>Plack::Loader::Delayed – Delay the loading of .psgi until the first run</p> <h2>SYNOPSIS</h2>
<pre><code>  plackup -s Starlet -L Delayed myapp.psgi</code></pre><h2>DESCRIPTION</h2>
<p>This loader delays the compilation of specified PSGI application until the first request time. This prevents bad things from happening with preforking web servers like Starlet, when your application manipulates resources such as sockets or database connections in the master startup process and then shared by children.</p>
<p>You can combine this loader with &quot;-M&quot; command line option, like:</p>

<pre>  plackup -s Starlet -MCatalyst -L Delayed myapp.psgi
</pre>
<p>loads the module Catalyst in the master process for the better process management with copy-on-write, however the application &quot;myapp.psgi&quot; is loaded per children.</p>
<p>Starman since version 0.2000 loads this loader by default unless you specify the command line option &quot;--preload-app&quot; for the starman executable.</p> <h2>DEVELOPERS</h2>
<p>Web server developers can make use of &quot;psgi_app_builder&quot; attribute callback set in Plack::Handler, to load the application earlier than the first request time.</p> <h2>AUTHOR</h2>
<p>Tatsuhiko Miyagawa</p> <h2>SEE ALSO</h2>
<p>plackup</p>
