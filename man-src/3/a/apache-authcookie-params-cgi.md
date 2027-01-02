---
title: "Apache::AuthCookie::Params::CGI(3)"
name: "apache-authcookie-params-cgi"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apache-authcookie-params-cgi/"
description: "Apache::AuthCookie::Params::CGI – Internal CGI Params Subclass"
---

<p>Apache::AuthCookie::Params::CGI – Internal CGI Params Subclass</p> <h2>VERSION</h2>
<p>version 3.32</p> <h2>SYNOPSIS</h2>
<pre><code> Internal Use Only!</code></pre><h2>DESCRIPTION</h2>
<p>This is a pure perl implementation of HTTP/CGI parameter processing for Apache::AuthCookie.</p> <h2>METHODS</h2> <h3>new($r)</h3>
<p>Constructor</p> <h3><b>request()</b>: scalar</h3>
<p>Get the apache request object</p> <h3><b>param()</b></h3>
<p>Get or set parameters. This manipulates the enderlying <b>params()</b> object. When called with no parameters returns the list of CGI parameter names. Return value depends on the arguments passed:</p>
<ul> <li><b>param()</b> <p>Return the list of CGI parameter names</p> </li> <li>param($field) <p>Return the value of the given CGI field. If the field has multiple values they will all be returned as a list.</p> </li> <li>param($field, @values) <p>Set the given CGI field value to the given values. Existing values will be replaced. =end</p> </li>
</ul> <h3><b>params()</b>: Hash::MultiValue</h3>
<p>Get the underlying CGI parameters. This is a merged version of <b>query_params()</b> and <b>body_params()</b>.</p> <h3><b>query_params()</b>: Hash::MultiValue</h3>
<p>Get the request query parameters.</p> <h3><b>body_params()</b>: Hash::MultiValue</h3>
<p>Get the request body parameters.</p> <h3><b>content_length()</b>: int</h3>
<p>Get the values of the &quot;Content-Length&quot; header. Returns 0 if the header is not present or empty.</p> <h3><b>content_type()</b>: string</h3>
<p>Get the value of the &quot;Content-Type&quot; header. Returns an empty string if the header is not present.</p> <h2>SOURCE</h2>
<p>The development version is on github at &lt;https://github.com/mschout/apache-authcookie&gt; and may be cloned from &lt;https://github.com/mschout/apache-authcookie.git&gt;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://github.com/mschout/apache-authcookie/issues&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>AUTHOR</h2>
<p>Michael Schout &lt;mschout@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2000 by Ken Williams.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
