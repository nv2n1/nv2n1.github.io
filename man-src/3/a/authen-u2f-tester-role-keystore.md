---
title: "Authen::U2F::Tester::Role::Keystore(3)"
name: "authen-u2f-tester-role-keystore"
section: "3"
letter: "a"
url: "/docs/linux/man/3-authen-u2f-tester-role-keystore/"
description: "Authen::U2F::Tester::Role::Keystore – U2F Tester Keystore Role."
---

<p>Authen::U2F::Tester::Role::Keystore – U2F Tester Keystore Role.</p> <h2>VERSION</h2>
<p>version 0.03</p> <h2>SYNOPSIS</h2>
<pre><code> package Authen::U2F::Tester::Keystore::Example;
 use Moose;
 use namespace::autoclean;
 with 'Authen::U2F::Tester::Role::Keystore';
 sub exists {
     my ($self, $handle) = @_;
     ...
     # if handle is valid and exists in the keystore:
     return 1;
     # else
     return 0;
 }
 sub put {
     my ($self, $private_key) = @_;
     # somehow generate a unique handle
     return $handle;
 }
 sub get {
     my ($self, $handle) = @_;
     $handle = decode_base64url($handle);
     # fetch the Crypt::PK::ECC private key object associated with this handle.
     return $pkec;
 }
 __PACKAGE__-&gt;meta-&gt;make_immutable;</code></pre><h2>DESCRIPTION</h2>
<p>This is a Moose::Role that Authen::U2F::Tester keystore's must consume. All required methods must be implemented by the consuming Moose class.</p> <h2>METHODS</h2> <h3>exists($handle): bool</h3>
<p>Check if the given handle (in Base64 URL format) exists (or is valid) in the key store.</p> <h3>get($handle): Crypt::PK::ECC</h3>
<p>Given the key handle (in Base64 URL format), return the private key (as a Crypt::PK::ECC object) associated with it in the key store.</p> <h3>put($private_key): scalar</h3>
<p>Save the given keypair in the keystore, returning a unique key handle that uniquely identifies the keypair. The returned handle should <b>NOT</b> be Base64 URL encoded. $private_key is a raw private key string.</p> <h3>remove($handle): void</h3>
<p>Remove the given key handle from the key store.</p> <h2>SOURCE</h2>
<p>The development version is on github at &lt;http://https://github.com/mschout/perl-authen-u2f-tester&gt; and may be cloned from &lt;git://https://github.com/mschout/perl-authen-u2f-tester.git&gt;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://github.com/mschout/perl-authen-u2f-tester/issues&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>AUTHOR</h2>
<p>Michael Schout &lt;mschout@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Michael Schout.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
