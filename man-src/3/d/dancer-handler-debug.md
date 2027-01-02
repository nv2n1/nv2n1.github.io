---
title: "Dancer::Handler::Debug(3)"
name: "dancer-handler-debug"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dancer-handler-debug/"
description: "Dancer::Handler::Debug – a debug handler for easy tracing"
---

<p>Dancer::Handler::Debug – a debug handler for easy tracing</p> <h2>VERSION</h2>
<p>version 1.3522</p> <h2>DESCRIPTION</h2>
<p>When developing a Dancer application, it can be useful to trace precisely what happen when a query is processed. This handler is here to provide the developer with a way to easily run the dancer application with the Perl debugger.</p>
<p>This handler will process only one query, based on the arguments given on the command line, which must follow the pattern</p>

<pre>    &lt;verb&gt; &lt;path&gt; &lt;parameter segment&gt; &lt;env variable&gt; &lt;even variable&gt;
</pre> <h2>USAGE</h2>
<pre>    # in bin/app.pl
    set apphandler =&gt; 'Debug';
    # then, run the app the following way
    perl -d bin/app.pl GET '/some/path/to/test' 
    # with arguments
    perl -d bin/app.pl GET '/some/path/to/test' 'with=parameters&amp;other=42'
    # with environment variables
    perl -d bin/app.pl GET '/some/path/to/test' '' HTTP_X_REQUESTED_WITH=XMLHttpRequest SERVER_NAME=fake
</pre> <h2>AUTHORS</h2>
<p>Dancer contributors</p> <h2>AUTHOR</h2>
<p>Dancer Core Developers</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2010 by Alexis Sukrieh.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
