---
title: "CGI::Application::Plugin::Authentication::Driver::Filter::strip(3)"
name: "cgi-application-plugin-authentication-driver-filter-strip"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-application-plugin-authentication-driver-filter-strip/"
description: "CGI::Application::Plugin::Authentication::Driver::Filter::strip – Filter that strips whitespace from the beginning and end of the string"
---

<p>CGI::Application::Plugin::Authentication::Driver::Filter::strip – Filter that strips whitespace from the beginning and end of the string</p> <h2>METHODS</h2> <h3>filter ( undef, $string )</h3>
<p>This strips whitespace from the beginning and end of the string and returns the result</p>

<pre> my $filtered = $class-&gt;filter(undef, &quot;  foobar\t\n&quot;); # 'foobar'
</pre> <h3>check ( undef, $string, $compare )</h3>
<p>This will lowercase the string and compare it against the comparison string and return true or false.</p>

<pre> if ($class-&gt;check(undef, &quot;  foobar\t\n&quot;, 'foobar')) {
     # they match
 }
</pre> <h2>SEE ALSO</h2>
<p>CGI::Application::Plugin::Authentication::Driver, <b><a href="/docs/linux/man/1-perl/">perl</a></b>(1)</p> <h2>AUTHOR</h2>
<p>Cees Hek &lt;ceeshek@gmail.com&gt;</p> <h2>LICENCE AND COPYRIGHT</h2>
<p>Copyright (c) 2005, SiteSuite. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
