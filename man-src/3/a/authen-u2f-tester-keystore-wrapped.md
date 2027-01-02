---
title: "Authen::U2F::Tester::Keystore::Wrapped(3)"
name: "authen-u2f-tester-keystore-wrapped"
section: "3"
letter: "a"
url: "/docs/linux/man/3-authen-u2f-tester-keystore-wrapped/"
description: "Authen::U2F::Tester::Keystore::Wrapped – Wrapped Keystore for Authen::U2F::Tester"
---

<p>Authen::U2F::Tester::Keystore::Wrapped – Wrapped Keystore for Authen::U2F::Tester</p> <h2>VERSION</h2>
<p>version 0.03</p> <h2>SYNOPSIS</h2>
<pre><code> my $key = Crypt::PK::ECC-&gt;new;
 ...
 my $keystore = Authen::U2F::Tester::Keystore-&gt;new(key =&gt; $key);
 my $keypair = Authen::U2F::Tester::Keypair-&gt;new;
 my $handle = $keystore-&gt;put($keypair-&gt;private_key);
 if ($keystore-&gt;exists($handle)) {
     my $pkec = $keystore-&gt;get($handle);
 }</code></pre><h2>DESCRIPTION</h2>
<p>This is a &quot;wrapped&quot; key store for Authen::U2F::Tester. This is the default key store used by Authen::U2F::Tester. This key store does not require any backing storage at all to keep track of registered keys. Instead, it generates key handles by encrypting the private key using the tester's private key and returns this encrypted value as the key handle. This is somewhat vaguely describe in the FIDO/U2F specifications as a &quot;wrapped&quot; key handle. My experience is that most of the U2F devices out there use some variation of this scheme because it allows the devices to be used with an infinite number of services as no local storage is required on the U2F device.</p>
<p>Storage of the key handle is not required because this class can tell if the handle is valid or not by trying to decrypt the passed in key handle. If decryption succeeds, then the handle is valid. Otherwise, the handle is not valid.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>Authen::U2F::Tester::Role::Keystore</dd>
</dl> <h2>SOURCE</h2>
<p>The development version is on github at &lt;http://https://github.com/mschout/perl-authen-u2f-tester&gt; and may be cloned from &lt;git://https://github.com/mschout/perl-authen-u2f-tester.git&gt;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://github.com/mschout/perl-authen-u2f-tester/issues&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>AUTHOR</h2>
<p>Michael Schout &lt;mschout@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Michael Schout.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
