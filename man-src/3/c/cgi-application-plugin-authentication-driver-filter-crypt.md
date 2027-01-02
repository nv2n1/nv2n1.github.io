---
title: "CGI::Application::Plugin::Authentication::Driver::Filter::crypt(3)"
name: "cgi-application-plugin-authentication-driver-filter-crypt"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-application-plugin-authentication-driver-filter-crypt/"
description: "CGI::Application::Plugin::Authentication::Driver::Filter::crypt – crypt Filter"
---

<p>CGI::Application::Plugin::Authentication::Driver::Filter::crypt – crypt Filter</p> <h2>METHODS</h2> <h3>filter ( undef, $string [, salt ] )</h3>
<p>This will generate a crypted string. The first parameter is always ignored, since there is only one way to use the crypt function. You can pass in an extra parameter to act as the salt.</p>

<pre> my $filtered = $class-&gt;filter(undef, 'foobar'); # mQvbWI43eDCAk
 -or-
 my $filtered = $class-&gt;filter(undef, 'foobar', 'AA'); # AAZk9Aj5/Ue0E
</pre> <h3>check ( undef, $string, $crypted )</h3>
<p>This will crypt the string, and compare it against the provided crypted string. The first parameter is always ignored, since there is only one way to use the crypt function.</p>

<pre> if ($class-&gt;check(undef, 'foobar', 'mQvbWI43eDCAk')) {
     # they match
 }
</pre> <h2>SEE ALSO</h2>
<p>CGI::Application::Plugin::Authentication::Driver, <b><a href="/docs/linux/man/1-perl/">perl</a></b>(1)</p> <h2>AUTHOR</h2>
<p>Cees Hek &lt;ceeshek@gmail.com&gt;</p> <h2>LICENCE AND COPYRIGHT</h2>
<p>Copyright (c) 2005, SiteSuite. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
