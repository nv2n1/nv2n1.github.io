---
title: "Apache::AuthCookie::Params::Base(3)"
name: "apache-authcookie-params-base"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apache-authcookie-params-base/"
description: "Apache::AuthCookie::Params::Base – Internal CGI AuthCookie Params Base Class"
---

<p>Apache::AuthCookie::Params::Base – Internal CGI AuthCookie Params Base Class</p> <h2>VERSION</h2>
<p>version 3.32</p> <h2>SYNOPSIS</h2>
<pre><code> Internal Use Only!</code></pre><h2>DESCRIPTION</h2>
<p>This is the base class for AuthCookie Params drivers.</p> <h2>METHODS</h2> <h3>new($r)</h3>
<p>Constructor. This will generate either an internal Apache::AuthCookie::Params::CGI object, or, if available, use libapreq2. Note that libapreq2 will not be used if you turned on &quot;Encoding&quot; support because libapreq2 does not have any support for unicode.</p> <h2>SOURCE</h2>
<p>The development version is on github at &lt;https://github.com/mschout/apache-authcookie&gt; and may be cloned from &lt;https://github.com/mschout/apache-authcookie.git&gt;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://github.com/mschout/apache-authcookie/issues&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>AUTHOR</h2>
<p>Michael Schout &lt;mschout@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2000 by Ken Williams.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
