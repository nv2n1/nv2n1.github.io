---
title: "CGI::Application::Plugin::Authentication::Driver::Filter::lc(3)"
name: "cgi-application-plugin-authentication-driver-filter-lc"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-application-plugin-authentication-driver-filter-lc/"
description: "CGI::Application::Plugin::Authentication::Driver::Filter::lc – Lowercase Filter"
---

<p>CGI::Application::Plugin::Authentication::Driver::Filter::lc – Lowercase Filter</p> <h2>METHODS</h2> <h3>filter ( undef, $string )</h3>
<p>This simply lowercases the string and returns it</p>

<pre> my $filtered = $class-&gt;filter(undef, 'FOOBAR'); # foobar
</pre> <h3>check ( undef, $string, $compare )</h3>
<p>This will lowercase $string and compare it against $compare and return true or false.</p>

<pre> if ($class-&gt;check(undef, 'FOOBAR', 'foobar')) {
     # they match
 }
</pre> <h2>SEE ALSO</h2>
<p>CGI::Application::Plugin::Authentication::Driver, <b><a href="/docs/linux/man/1-perl/">perl</a></b>(1)</p> <h2>AUTHOR</h2>
<p>Cees Hek &lt;ceeshek@gmail.com&gt;</p> <h2>LICENCE AND COPYRIGHT</h2>
<p>Copyright (c) 2005, SiteSuite. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
