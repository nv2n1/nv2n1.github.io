---
title: "Authen::U2F::Tester::RegisterResponse(3)"
name: "authen-u2f-tester-registerresponse"
section: "3"
letter: "a"
url: "/docs/linux/man/3-authen-u2f-tester-registerresponse/"
description: "Authen::U2F::Tester::RegisterResponse – U2F Tester Registration Response"
---

<p>Authen::U2F::Tester::RegisterResponse – U2F Tester Registration Response</p> <h2>VERSION</h2>
<p>version 0.03</p> <h2>SYNOPSIS</h2>
<pre><code> use Authen::U2F::Tester;
 my $tester = Authen::U2F::Tester-&gt;new(...);
 my $res = $tester-&gt;register(...);
 print $res-&gt;client_data;
 print $res-&gt;registration_data;
 # print the binary response in hex format
 print unpack 'H*', $res-&gt;response;</code></pre><h2>DESCRIPTION</h2>
<p>This class represents a successful response to a registration request.</p> <h2>METHODS</h2> <h3><b>registration_data()</b>: string</h3>
<p>Get the registration data from the tester's register request, in Base64 URL encoding.</p> <h2>SEE ALSO</h2>
<ul> <li>Authen::U2F::Tester::Role::Response</li> <li>Authen::U2F::Tester</li>
</ul> <h2>SOURCE</h2>
<p>The development version is on github at &lt;http://https://github.com/mschout/perl-authen-u2f-tester&gt; and may be cloned from &lt;git://https://github.com/mschout/perl-authen-u2f-tester.git&gt;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://github.com/mschout/perl-authen-u2f-tester/issues&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>AUTHOR</h2>
<p>Michael Schout &lt;mschout@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Michael Schout.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
