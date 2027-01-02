---
title: "CGI::Application::Plugin::Authentication::Driver::Filter::md5(3)"
name: "cgi-application-plugin-authentication-driver-filter-md5"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-application-plugin-authentication-driver-filter-md5/"
description: "CGI::Application::Plugin::Authentication::Driver::Filter::md5 – MD5 filter"
---

<p>CGI::Application::Plugin::Authentication::Driver::Filter::md5 – MD5 filter</p> <h2>METHODS</h2> <h3>filter ( (hex base64 binary), $string )</h3>
<p>This will generate an MD5 hash of the string in the requested format. By default, hex encoding is used.</p>

<pre> my $filtered = $class-&gt;filter('base64', 'foobar'); # OFj2IjCsPJFfMAxmQxLGPw
 -or-
 my $filtered = $class-&gt;filter(undef, 'foobar'); # 3858f62230ac3c915f300c664312c63f
</pre> <h3>check ( (hex base64 binary), $string, $md5 )</h3>
<p>This will generate an MD5 hash of the string, and compare it against the provided MD5 string. If no encoding type is specified, the length of the MD5 string will be tested to see what format it is in.</p>

<pre> if ($class-&gt;check(undef, 'foobar', '3858f62230ac3c915f300c664312c63f')) {
     # they match
 }
</pre> <h2>SEE ALSO</h2>
<p>CGI::Application::Plugin::Authentication::Driver, Digest::MD5, <b><a href="/docs/linux/man/1-perl/">perl</a></b>(1)</p> <h2>AUTHOR</h2>
<p>Cees Hek &lt;ceeshek@gmail.com&gt;</p> <h2>LICENCE AND COPYRIGHT</h2>
<p>Copyright (c) 2005, SiteSuite. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
