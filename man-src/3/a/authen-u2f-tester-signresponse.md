---
title: "Authen::U2F::Tester::SignResponse(3)"
name: "authen-u2f-tester-signresponse"
section: "3"
letter: "a"
url: "/docs/linux/man/3-authen-u2f-tester-signresponse/"
description: "Authen::U2F::Tester::SignResponse – U2F Tester Sign Response"
---

<p>Authen::U2F::Tester::SignResponse – U2F Tester Sign Response</p> <h2>VERSION</h2>
<p>version 0.03</p> <h2>SYNOPSIS</h2>
<pre><code> my $res = $tester-&gt;sign($app_id, $challenge, @keyhandles);
 print $res-&gt;client_data;
 print $res-&gt;key_handle;
 print unpack 'H*', $res-&gt;response;</code></pre><h2>DESCRIPTION</h2>
<p>This class is a signing response from a U2F signing request.</p> <h2>METHODS</h2> <h3><b>key_handle()</b>: string</h3>
<p>Get the key handle, in Base64 URL format.</p> <h3><b>signature_data()</b>: string</h3>
<p>Get the signature data from the response, in Base64 URL encoded format.</p> <h2>SEE ALSO</h2>
<ul> <li>Authen::U2F::Tester::Role::Response</li> <li>Authen::U2F::Tester</li>
</ul> <h2>SOURCE</h2>
<p>The development version is on github at &lt;http://https://github.com/mschout/perl-authen-u2f-tester&gt; and may be cloned from &lt;git://https://github.com/mschout/perl-authen-u2f-tester.git&gt;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://github.com/mschout/perl-authen-u2f-tester/issues&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>AUTHOR</h2>
<p>Michael Schout &lt;mschout@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Michael Schout.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
