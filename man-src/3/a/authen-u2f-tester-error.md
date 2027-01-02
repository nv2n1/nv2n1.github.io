---
title: "Authen::U2F::Tester::Error(3)"
name: "authen-u2f-tester-error"
section: "3"
letter: "a"
url: "/docs/linux/man/3-authen-u2f-tester-error/"
description: "Authen::U2F::Tester::Error – Authen::U2F::Tester Error Response"
---

<p>Authen::U2F::Tester::Error – Authen::U2F::Tester Error Response</p> <h2>VERSION</h2>
<p>version 0.03</p> <h2>SYNOPSIS</h2>
<pre><code> $r = $tester-&gt;register(...);
 # or
 $r = $tester-&gt;sign(...);
 unless ($r-&gt;is_success) {
     print $r-&gt;error_code;
     print $r-&gt;error_message;
 }</code></pre><h2>DESCRIPTION</h2>
<p>This object is returned from Authen::U2F::Tester sign or register requests if the request resulted in an error.</p> <h2>METHODS</h2> <h3>new(int)</h3>
<p>Single arg constructor. Argument is a U2F error code. See Authen::U2F::Tester::Const for constants that should be used for this.</p> <h3><b>error_code()</b>: int</h3>
<p>Get the error code</p> <h3><b>error_message()</b>: string</h3>
<p>Get the error message</p> <h3><b>is_success()</b>: bool</h3>
<p>Returns false as this object is only returned for errors.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>Authen::U2F::Tester</dd>
</dl> <h2>SOURCE</h2>
<p>The development version is on github at &lt;http://https://github.com/mschout/perl-authen-u2f-tester&gt; and may be cloned from &lt;git://https://github.com/mschout/perl-authen-u2f-tester.git&gt;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://github.com/mschout/perl-authen-u2f-tester/issues&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>AUTHOR</h2>
<p>Michael Schout &lt;mschout@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Michael Schout.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
