---
title: "CGI::Application::Plugin::Authentication::Driver::Filter::sha1(3)"
name: "cgi-application-plugin-authentication-driver-filter-sha1"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-application-plugin-authentication-driver-filter-sha1/"
description: "CGI::Application::Plugin::Authentication::Driver::Filter::sha1 – SHA1 Password filter"
---

<p>CGI::Application::Plugin::Authentication::Driver::Filter::sha1 – SHA1 Password filter</p> <h2>METHODS</h2> <h3>filter ( (hex base64 binary), $string )</h3>
<p>This will generate an SHA1 hash of the string in the requested format. By default, hex encoding is used.</p>

<pre> my $filtered = $class-&gt;filter('base64', 'foobar'); # iEPX+SQWIR3p67lj/0zigSWTKHg
 -or-
 my $filtered = $class-&gt;filter(undef, 'foobar'); # 8843d7f92416211de9ebb963ff4ce28125932878
</pre> <h3>check ( (hex base64 binary), $string, $sha1 )</h3>
<p>This will generate an SHA1 hash of the string, and compare it against the provided SHA1 string. If no encoding type is specified, the length of the SHA1 string will be tested to see what format it is in.</p>

<pre> if ($class-&gt;check(undef, 'foobar', '8843d7f92416211de9ebb963ff4ce28125932878')) {
     # they match
 }
</pre> <h2>SEE ALSO</h2>
<p>CGI::Application::Plugin::Authentication::Driver, Digest::SHA, <b><a href="/docs/linux/man/1-perl/">perl</a></b>(1)</p> <h2>AUTHOR</h2>
<p>Cees Hek &lt;ceeshek@gmail.com&gt;</p> <h2>LICENCE AND COPYRIGHT</h2>
<p>Copyright (c) 2005, SiteSuite. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
