---
title: "Authen::U2F::Tester::Role::Response(3)"
name: "authen-u2f-tester-role-response"
section: "3"
letter: "a"
url: "/docs/linux/man/3-authen-u2f-tester-role-response/"
description: "Authen::U2F::Tester::Role::Response – U2F Successful Response Role"
---

<p>Authen::U2F::Tester::Role::Response – U2F Successful Response Role</p> <h2>VERSION</h2>
<p>version 0.03</p> <h2>SYNOPSIS</h2>
<pre><code> # This is used by successful tester U2F responses</code></pre><h2>DESCRIPTION</h2>
<p>This is a role used by successful Authen::U2F::Tester responses. Successful responses consume this role.</p> <h2>METHODS</h2> <h3><b>response()</b>: scalar</h3>
<p>Get the raw U2F register response. This is a binary string representing a successful registration response. See The FIDO Specification &lt;https://fidoalliance.org/specs/fido-u2f-v1.2-ps-20170411/fido-u2f-raw-message-formats-v1.2-ps-20170411.html#registration-response-message-success&gt; for the details on the contents of this string.</p> <h3><b>error_code()</b>: int</h3>
<p>Get the error code</p> <h3><b>client_data()</b></h3>
<p>Get the client data from the request, in Base64 URL format.</p> <h3><b>is_success()</b>: bool</h3>
<p>Returns true if the response was successful, false otherwise.</p> <h2>SEE ALSO</h2>
<ul> <li>Authen::U2F::Tester::RegisterResponse</li> <li>Authen::U2F::Tester::SignResponse</li> <li>Authen::U2F::Tester</li>
</ul> <h2>SOURCE</h2>
<p>The development version is on github at &lt;http://https://github.com/mschout/perl-authen-u2f-tester&gt; and may be cloned from &lt;git://https://github.com/mschout/perl-authen-u2f-tester.git&gt;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://github.com/mschout/perl-authen-u2f-tester/issues&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>AUTHOR</h2>
<p>Michael Schout &lt;mschout@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Michael Schout.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
