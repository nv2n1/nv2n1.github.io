---
title: "Authen::U2F::Tester::Const(3)"
name: "authen-u2f-tester-const"
section: "3"
letter: "a"
url: "/docs/linux/man/3-authen-u2f-tester-const/"
description: "Authen::U2F::Tester::Const – Constants for Authen::U2F::Tester"
---

<p>Authen::U2F::Tester::Const – Constants for Authen::U2F::Tester</p> <h2>VERSION</h2>
<p>version 0.03</p> <h2>SYNOPSIS</h2>
<pre><code> # import constants explicitly by name
 use Authen::U2F::Tester::Const qw(OK DEVICE_INELIGIBLE);
 # import all constants
 use Authen::U2F::Tester::Const ':all';
 # example of a sign() request where the device has not been registered
 my $r = $tester-&gt;sign(...);
 if ($r-&gt;error_code == DEVICE_INELIGIBLE) {
    die "this device has not been registered";
 }</code></pre><h2>DESCRIPTION</h2>
<p>This module provides error constants that are used by Authen::U2F::Tester.</p> <h2>ATTRIBUTES</h2> <h3>OK</h3>
<p>This error code indicates a successful response.</p> <h3>OTHER_ERROR</h3>
<p>This error indicates some other error happened.</p> <h3>BAD_REQUEST</h3>
<p>This error code indicates the request cannot be processed.</p> <h3>CONFIGURATION_UNSUPPORTED</h3>
<p>This error code indicates the client configuration is not supported.</p> <h3>DEVICE_INELIGIBLE</h3>
<p>This error code indicates that the device is not eligible for this request. For a registration request, this may mean the device has already been registered. For a signing request, this may mean the device was never registered.</p> <h3>TIMEOUT</h3>
<p>This error code indicates a timeout occurred waiting for the request to be satisfied.</p> <h2>SOURCE</h2>
<p>The development version is on github at &lt;http://https://github.com/mschout/perl-authen-u2f-tester&gt; and may be cloned from &lt;git://https://github.com/mschout/perl-authen-u2f-tester.git&gt;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://github.com/mschout/perl-authen-u2f-tester/issues&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>AUTHOR</h2>
<p>Michael Schout &lt;mschout@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Michael Schout.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
