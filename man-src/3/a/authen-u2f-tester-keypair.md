---
title: "Authen::U2F::Tester::Keypair(3)"
name: "authen-u2f-tester-keypair"
section: "3"
letter: "a"
url: "/docs/linux/man/3-authen-u2f-tester-keypair/"
description: "Authen::U2F::Tester::Keypair – Authen::U2F::Tester Keypair Object"
---

<p>Authen::U2F::Tester::Keypair – Authen::U2F::Tester Keypair Object</p> <h2>VERSION</h2>
<p>version 0.03</p> <h2>SYNOPSIS</h2>
<pre><code> my $keypair = Authen::U2F::Tester::Keypair-&gt;new;
 # private key in DER format
 my $private_key = $keypair-&gt;private_key;
 # public key in DER format
 my $public_key = $keypair-&gt;public_key;
 print $keypair-&gt;handle;</code></pre><h2>DESCRIPTION</h2>
<p>This module manages Crypt::PK::ECC keypairs for Authen::U2F::Tester.</p> <h2>METHODS</h2> <h3><b>new()</b></h3> <h3>new($keypair)</h3>
<p>Construct a new keypair object. A Crypt::PK::ECC object can be passed to the constructor. Otherwise a new keypair will be generated on demand.</p> <h3><b>keypair()</b>: Crypt::PK::ECC</h3>
<p>Gets the keypair for this object. If a keypair was not passed to the constructor, a new key will be generated.</p> <h3><b>public_key()</b>: scalar</h3>
<p>Get the public key (in &quot;DER&quot; format) for this keypair.</p> <h3><b>private_key()</b>: scalar</h3>
<p>Get the private key (in &quot;DER&quot; format) for this keypair.</p> <h2>SOURCE</h2>
<p>The development version is on github at &lt;http://https://github.com/mschout/perl-authen-u2f-tester&gt; and may be cloned from &lt;git://https://github.com/mschout/perl-authen-u2f-tester.git&gt;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://github.com/mschout/perl-authen-u2f-tester/issues&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>AUTHOR</h2>
<p>Michael Schout &lt;mschout@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Michael Schout.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
