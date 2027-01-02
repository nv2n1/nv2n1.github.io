---
title: "Apache::AuthCookie::FAQ(3)"
name: "apache-authcookie-faq"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apache-authcookie-faq/"
description: "Apache::AuthCookie::FAQ – Frequently Asked Questions about Apache::AuthCookie."
---

<p>Apache::AuthCookie::FAQ – Frequently Asked Questions about Apache::AuthCookie.</p> <h2>VERSION</h2>
<p>version 3.32</p> <h2>DESCRIPTION</h2>
<p>This document serves to answer the most frequently asked questions about Apache::AuthCookie.</p> <h3>How can I protect an entire site (/) with Apache::AuthCookie?</h3>
<p>You have to give an Apache &quot;require&quot; directive that applies to all requests for <b>except</b> for your login handler. The easiest way to do this is to override the auth handlers for your login script. For example, if your login handler is &quot;/LOGIN&quot;, then you need to use something like the following:</p>

<pre> &lt;Location /&gt;
   AuthType My::AuthCookieHandler
   AuthName Whatever
   PerlAuthenHandler My::AuthCookieHandler-&gt;authenticate
   PerlAuthzHandler My::AuthCookieHandler-&gt;authorize
   require valid-user
 &lt;/Location&gt;
 &lt;Location /LOGIN&gt;
   PerlAuthenHandler Apache2::Const::OK
   PerlAuthzHandler Apache2::Const::OK
 &lt;/Location&gt;
 ...
</pre> <h2>SOURCE</h2>
<p>The development version is on github at &lt;https://github.com/mschout/apache-authcookie&gt; and may be cloned from &lt;https://github.com/mschout/apache-authcookie.git&gt;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://github.com/mschout/apache-authcookie/issues&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>AUTHOR</h2>
<p>Michael Schout &lt;mschout@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2000 by Ken Williams.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
