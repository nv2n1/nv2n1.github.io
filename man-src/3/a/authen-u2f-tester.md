---
title: "Authen::U2F::Tester(3)"
name: "authen-u2f-tester"
section: "3"
letter: "a"
url: "/docs/linux/man/3-authen-u2f-tester/"
description: "Authen::U2F::Tester – FIDO/U2F Authentication Test Client"
---

<p>Authen::U2F::Tester – FIDO/U2F Authentication Test Client</p> <h2>VERSION</h2>
<p>version 0.03</p> <h2>SYNOPSIS</h2>
<pre><code> my $tester = Authen::U2F::Tester-&gt;new(
     cert_file =&gt; $certfile,
     key_file  =&gt; $keyfile);
 #
 # Test a U2F registration
 #
 my $app_id = 'https://www.example.com';
 my $challenge = Authen::U2F-&gt;challenge;
 my $r = $tester-&gt;register($app_id, $challenge);
 unless ($r-&gt;is_success) {
     die $r-&gt;error_message;
 }
 print $res-&gt;client_data;
 print $res-&gt;registration_data;
 # the fields in $res can be used to verify the registration using
 # Authen::U2F
 my ($handle, $key) = Authen::U2F-&gt;registration_verify(
     challenge         =&gt; $challenge,
     app_id            =&gt; $app_id,
     origin            =&gt; $origin,
     registration_data =&gt; $res-&gt;registration_data,
     client_data       =&gt; $res-&gt;client_data);
 #
 # Test a U2F Signing request
 #
 $r = $tester-&gt;sign($app_id, $challenge, $handle);
 unless ($r-&gt;is_success) {
     die $r-&gt;error_message;
 }
 print $res-&gt;client_data;
 print $res-&gt;signature_data;
 # verify the signing request with Authen::U2F
 Authen::U2F-&gt;signature_verify(
     challenge      =&gt; $challenge,
     app_id         =&gt; $app_id,
     origin         =&gt; $app_id,
     key_handle     =&gt; $handle,
     key            =&gt; $key,
     signature_data =&gt; $r-&gt;signature_data,
     client_data    =&gt; $r-&gt;client_data);</code></pre><h2>DESCRIPTION</h2>
<p>This module implements a FIDO/U2F tester that can be used for testing web applications that support FIDO/U2F. Think of this module as a &quot;virtual&quot; U2F security key.</p> <h2>METHODS</h2> <h3>new(%args)</h3>
<p>Constructor.</p>
<p>The following arguments are required:</p>
<ul> <li>key_file <p>The location of the private key file.</p> </li> <li>cert_file <p>The location of the &quot;X.509&quot; certificate file.</p> </li>
</ul>
<p>Alternatively, the key and certificate can be passed in directly as objects:</p>
<ul> <li>key <p>An Crypt::PK::ECC object.</p> </li> <li>certificate <p>An Crypt::OpenSSL::X509 object.</p> </li>
</ul>
<p>In order to create and use the tester, you will need both an Elliptic Curve key, and a SSL X.509 certificate. The key can be generated using OpenSSL:</p>

<pre> % openssl ecparam -name secp256r1 -genkey -noout -out key.pem
</pre>
<p>Then this key can be used to generate a self signed X.509 certificate:</p>

<pre> % openssl req -key key.pem -x509 -days 3560 -sha256 \
     -subj '/C=US/ST=Texas/O=Untrusted U2F Org/CN=virtual-u2f' \
     -out cert.pem
</pre>
<p>Note that this key is also used to encrypt key handles that the tester generates for registration requests.</p> <h3><b>key()</b>: Crypt::PK::ECC</h3>
<p>Get the key for this tester.</p> <h3><b>keystore()</b>: Authen::U2F::Tester::Role::Keystore</h3>
<p>This returns the key store instance that the tester uses. The default key store is a &quot;wrapped&quot; key store as described in the FIDO/U2F specs. What this means is it does not actually store anything, but instead encrypts the private key using the tester's private key, and returns that as the key handle. This key store will accept any encrypted private key as a valid key handle so long as it can be decrypted by the tester's private key. This is similar to how many physical U2F devices work in the real world. See Authen::U2F::Tester::Keystore::Wrapped for more information.</p> <h3><b>certificate()</b>: Crypt::OpenSSL::X509</h3>
<p>Get the SSL certificate that this tester uses.</p> <h3>register($app_id, $challenge, @keyhandles): Authen::U2F::Tester::RegisterResponse</h3>
<p>Complete a registration request.</p>
<p>Returns a Authen::U2F::Tester::RegisterResponse on success, or an Authen::U2F::Error object on failure.</p>
<p>Arguments are:</p>
<ul> <li>app_id: string <p>The application id</p> </li> <li>challenge: string <p>The challenge parameter, in Base64 URL encoded format</p> </li> <li>keyhandles: list (optional) <p>List of already registered keyhandles for the current user, in Base64 URL format.</p> </li>
</ul>
<p>Example:</p>

<pre> my $app_id = 'https://www.example.com';
 my $challenge = Authen::U2F-&gt;challenge;
 my $res = $tester-&gt;register($app_id, $challenge);
 unless ($res-&gt;is_success) {
     die $res-&gt;error_message;
 }
</pre> <h3>sign($app_id, $challenge, @keyhandles)</h3>
<p>Complete a U2F signing request. Returns a Authen::U2F::Tester::SignResponse object on success, Authen::U2F::Error object otherwise.</p>
<p>Arguments are:</p>
<ul> <li>app_id <p>The appId value</p> </li> <li>challenge <p>The challenge parameter, in Base64 URL encoded format</p> </li> <li>keyhandles <p>List of possible keyhandles, in Base64 URL encoded format</p> </li>
</ul>
<p>Example:</p>

<pre> my $app_id = 'https://www.example.com';
 my $challenge = Authen::U2F-&gt;challenge;
 my $res = $tester-&gt;sign($app_id, $challenge, $keyhandle);
 unless ($res-&gt;is_success) {
     die $res-&gt;error_message;
 }
 # signature and client data, which should be sent to relaying party for
 # verification.
 print $res-&gt;signature_data;
 print $res-&gt;client_data;
</pre> <h2>SOURCE</h2>
<p>The development version is on github at &lt;http://https://github.com/mschout/perl-authen-u2f-tester&gt; and may be cloned from &lt;git://https://github.com/mschout/perl-authen-u2f-tester.git&gt;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://github.com/mschout/perl-authen-u2f-tester/issues&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>AUTHOR</h2>
<p>Michael Schout &lt;mschout@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Michael Schout.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
