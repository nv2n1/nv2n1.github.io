---
title: "Plack::Handler::Feersum(3)"
name: "plack-handler-feersum"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plack-handler-feersum/"
description: "Plack::Handler::Feersum – plack adapter for Feersum"
---

<p>Plack::Handler::Feersum – plack adapter for Feersum</p> <h2>SYNOPSIS</h2>
<pre><code>    plackup -s Feersum app.psgi
    plackup -s Feersum --listen localhost:8080 app.psgi
    plackup -s Feersum --pre-fork=4 -MMy::App -L delayed app.psgi</code></pre><h2>DESCRIPTION</h2>
<p>This is a stub module that allows Feersum to be loaded up under &quot;plackup&quot; and other Plack tools. Set $ENV{PLACK_SERVER} to 'Feersum' or use the -s parameter to plackup to use Feersum under Plack.</p> <h3>Experimental Features</h3>
<p>A &quot;--pre-fork=N&quot; parameter can be specified to put feersum into pre-forked mode where N is the number of child processes. The &quot;--preload-app&quot; parameter that Starlet supports isn't supported yet. The fork is run immediately after startup and after the app is loaded (i.e. in the run() method).</p> <h2>METHODS</h2>
<dl> 
<dt>assign_request_handler($app)</dt> 
<dd>Assigns the PSGI request handler to Feersum. <p>Also sets up a SIGTERM handler to call the quit() method so that Plack::Loader::Restarter will work.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>Most of the functionality is in Feersum::Runner (the base class)</p> <h2>AUTHOR</h2>
<p>Jeremy Stashewsky, &quot;stash@cpan.org&quot;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2010 by Jeremy Stashewsky &amp; Socialtext Inc.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.7 or, at your option, any later version of Perl 5 you may have available.</p>
