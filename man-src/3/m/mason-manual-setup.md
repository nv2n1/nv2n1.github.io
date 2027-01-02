---
title: "Mason::Manual::Setup(3)"
name: "mason-manual-setup"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mason-manual-setup/"
description: "Mason::Manual::Setup – Setting up Mason"
---

<p>Mason::Manual::Setup – Setting up Mason</p> <h2>SETUP</h2> <h3>Web development</h3>
<p>The most common use of Mason is to generate dynamic web content.</p>
<p>Poet is a web framework designed specifically to work with Mason. Given an HTTP request, Poet generates a corresponding Mason request, and uses the output from Mason to form the HTTP response. Poet takes care of the web development details that are outside of Mason's domain, such as server integration and configuration. Poet::Manual::Tutorial shows how to set up a Poet/Mason site in great detail.</p>
<p>Mason can also be used in the popular web frameworks Catalyst and Dancer, as a drop-in replacement for their default template engines. See Catalyst::View::Mason2 and Dancer::Template::Mason2.</p> <h3>Non-web development</h3>
<p>Mason can be used to generate any kind of dynamic content. I have personally used it to generate Apache configuration files, emails, and C++ code.</p>
<p>To use Mason from a script or library, use the Mason::Interp API:</p>

<pre>    my $interp = Mason-&gt;new(
        comp_root =&gt; '/path/to/comps',
        data_dir  =&gt; '/path/to/data',
        ...
    );
    my $output = $interp-&gt;run( '/request/path', foo =&gt; 5 )-&gt;output();
</pre>
<p>If you want to process a directory with a mix of Mason templates and static files, check out Any::Template::ProcessDir.</p>
<p>To try out Mason syntax from the command line, use the mason script:</p>

<pre>    % mason
    2 + 2 = &lt;% 2+2 %&gt;
    ^D
    2 + 2 = 4
</pre> <h2>LOGGING</h2>
<p>Mason uses Log::Any to log various events, such as the start and end of each request. You can direct thesse logs to the output of your choice; see Log::Any::Adapter. If you don't specify anything then the logs will go into the void.</p> <h2>SEE ALSO</h2>
<p>Mason</p> <h2>AUTHOR</h2>
<p>Jonathan Swartz &lt;swartz@pobox.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2012 by Jonathan Swartz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
