---
title: "CGI::Application::Plugin::Authentication::Driver::Filter::uc(3)"
name: "cgi-application-plugin-authentication-driver-filter-uc"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-application-plugin-authentication-driver-filter-uc/"
description: "CGI::Application::Plugin::Authentication::Driver::Filter::uc – Uppercase Filter"
---

<p>CGI::Application::Plugin::Authentication::Driver::Filter::uc – Uppercase Filter</p> <h2>METHODS</h2> <h3>filter ( undef, $string )</h3>
<p>This simply uppercases the string and returns it</p>

<pre> my $filtered = $class-&gt;filter(undef, 'foobar'); # FOOBAR
</pre> <h3>check ( undef, $string, $compare )</h3>
<p>This will uppercase the string and compare it against the comparison string and return true or false.</p>

<pre> if ($class-&gt;check(undef, 'foobar', 'FOOBAR')) {
     # they match
 }
</pre> <h2>SEE ALSO</h2>
<p>CGI::Application::Plugin::Authentication::Driver, <b><a href="/docs/linux/man/1-perl/">perl</a></b>(1)</p> <h2>AUTHOR</h2>
<p>Cees Hek &lt;ceeshek@gmail.com&gt;</p> <h2>LICENCE AND COPYRIGHT</h2>
<p>Copyright (c) 2005, SiteSuite. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
