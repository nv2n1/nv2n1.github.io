---
title: "Dancer::Handler::PSGI(3)"
name: "dancer-handler-psgi"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dancer-handler-psgi/"
description: "Dancer::Handler::PSGI – a PSGI handler for Dancer applications"
---

<p>Dancer::Handler::PSGI – a PSGI handler for Dancer applications</p> <h2>VERSION</h2>
<p>version 1.3522</p> <h2>DESCRIPTION</h2>
<p>This handler allows Dancer applications to run as part of PSGI stacks. Dancer will automatically determine when running in a PSGI environment and enable this handler, such that calling &quot;dance&quot; will return a valid PSGI application.</p>
<p>You may enable Plack middleware in your configuration file under the &quot;plack_middlewares&quot; key. See Dancer::Cookbook for more information.</p>
<p>Note that you must have Plack installed for this handler to work.</p> <h2>USAGE</h2>
<pre>    # in bin/app.pl
    set apphandler =&gt; 'Debug';
    # then, run the app the following way
    perl -d bin/app.pl GET '/some/path/to/test' 'with=parameters&amp;other=42'
</pre> <h2>AUTHORS</h2>
<p>Dancer contributors</p> <h2>AUTHOR</h2>
<p>Dancer Core Developers</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2010 by Alexis Sukrieh.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
