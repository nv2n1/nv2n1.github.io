---
title: "SMIME(3)"
name: "smime"
section: "3"
letter: "s"
url: "/docs/linux/man/3-smime/"
description: "Crypt::SMIME – S/MIME message signing, verification, encryption and decryption"
---

<p>Crypt::SMIME – S/MIME message signing, verification, encryption and decryption</p> <h2>SYNOPSIS</h2>
<pre><code>  use Crypt::SMIME;
  my $plain = &lt;&lt;'EOF';
  From: alice@example.org
  To: bob@example.com
  Subject: Crypt::SMIME test
  This is a test mail. Please ignore...
  EOF
  my $smime = Crypt::SMIME-&gt;new();
  $smime-&gt;setPrivateKey($privkey, $crt);
  # $smime-&gt;setPublicKey([$icacert]); # if need be.
  my $signed = $smime-&gt;sign($plain);
  print $signed;</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a class for handling S/MIME messages. It can sign, verify, encrypt and decrypt messages. It requires libcrypto (&lt;http://www.openssl.org&gt;).</p> <h2>EXPORTS</h2>
<p>No symbols are exported by default. The following symbols can optionally be exported:</p>
<dl> 
<dt>&quot;NO_CHECK_CERTIFICATE&quot;</dt> 
<dd>See &quot;<b>check()</b>&quot;.</dd> 
<dt>&quot;CRL_CHECK&quot;</dt> 
 
<dt>&quot;CRL_CHECK_ALL&quot;</dt> 
<dd>See &quot;<b>setVerifyFlags()</b>&quot;.</dd> 
<dt>&quot;FORMAT_SMIME&quot;</dt> 
 
<dt>&quot;FORMAT_ASN1&quot;</dt> 
 
<dt>&quot;FORMAT_PEM&quot;</dt> 
<dd>See &quot;<b>extractCertificates()</b>&quot;.</dd> 
<dt>&quot;:constants&quot;</dt> 
<dd>Export all of the above.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt><b>new()</b></dt> 
<dd> <pre>  my $smime = Crypt::SMIME-&gt;new();
    </pre> <p>The constructor takes no arguments.</p> </dd> 
<dt><b>setPrivateKey()</b></dt> 
<dd> <pre>  $smime-&gt;setPrivateKey($key, $crt);
  $smime-&gt;setPrivateKey($key, $crt, $password);
    </pre> <p>Store a private key and its X.509 certificate into the instance. The private key will be used for signing and decryption. Note that this method takes a PEM string, not a name of a file which contains a key or a certificate.</p> <p>The private key and certificate must be encoded in PEM format. The method dies if it fails to load the key.</p> </dd> 
<dt><b>setPrivateKeyPkcs12()</b></dt> 
<dd> <pre>  $smime-&gt;setPrivateKeyPkcs12($key, $pkcs12);
  $smime-&gt;setPrivateKeyPkcs12($key, $pkcs12, $password);
    </pre> <p>Load a private key and its X.509 certificate from PKCS#12 into the instance. The private key will be used for signing and decryption. The method dies if it fails to load PKCS12.</p> </dd> 
<dt><b>setPublicKey()</b></dt> 
<dd> <pre>  $smime-&gt;setPublicKey($crt);
  $smime-&gt;setPublicKey([$crt1, $crt2, ...]);
    </pre> <p>Store one or more X.509 certificates into the instance. The public keys will be used for signing, verification and encryption.</p> <p>The certificates must be encoded in PEM format. The method dies if it fails to load the certificates.</p> </dd> 
<dt><b>setPublicKeyStore()</b></dt> 
<dd> <pre>  $smime-&gt;setPublicKeyStore($path, ...);
    </pre> <p>Set the paths of file or directory containing trusted certificates. The certificate stores will be used for verification.</p> <p>The method dies if it fails to load the certificate stores.</p> </dd> 
<dt><b>sign()</b></dt> 
<dd> <pre>  $signed_mime = $smime-&gt;sign($raw_mime);
    </pre> <p>Sign a MIME message and return an S/MIME message. The signature is always detached.</p> <p>Any headers except &quot;Content-*&quot;, &quot;MIME-*&quot; and &quot;Subject&quot; will be moved to the top-level of the MIME message. &quot;Subject&quot; header will be copied to both of the plain text part and the top-level for mail clients which can't properly handle S/MIME messages.</p> <p>The resulting message will be tainted if any of the original MIME message, the private key or its certificate is tainted.</p> </dd> 
<dt><b>signonly()</b></dt> 
<dd> <pre>  $sign = $smime-&gt;signonly($prepared_mime);
    </pre> <p>Generate a signature from a MIME message. The resulting signature is encoded in Base64. The MIME message to be passed to this method should be preprocessed beforehand by the <b>prepareSmimeMessage()</b> method. You would rarely need to call this method directly.</p> <p>The resulting signature will be tainted if any of the original MIME message, the private key or its certificate is tainted.</p> </dd> 
<dt><b>prepareSmimeMessage()</b></dt> 
<dd> <pre>  ($prepared_mime, $outer_header)
      = $smime-&gt;prepareSmimeMessage($source_mime);
    </pre> <p>Preprocess a MIME message to be signed. $prepared_mime will be a string containing the processed MIME message, and $outer_header will be a string that is a list of headers to be moved to the top-level of MIME message. You would rarely need to call this method directly.</p> <p>The entity body of $source_mime will be directly copied to $prepared_mime. Any headers of $source_mime except &quot;Content-*&quot;, &quot;MIME-*&quot; and &quot;Subject&quot; will be copied to $prepared_mime, and those excluded headers will be copied to $outer_header. Note that the &quot;Subject&quot; header will be copied to both side exceptionally.</p> </dd> 
<dt><b>check()</b></dt> 
<dd> <pre>  use Crypt::SMIME qw(:constants);
  $source_mime = $smime-&gt;check($signed_mime);
  $source_mime = $smime-&gt;check($signed_mime, $flags);
    </pre> <p>Verify a signature of S/MIME message and return a MIME message. The method dies if it fails to verify it.</p> <p>When the option &quot;Crypt::SMIME::NO_CHECK_CERTIFICATE&quot; is given as $flags, the signer's certificate chain is not verified. The default value for $flags is 0, which performs all the verifications.</p> <p>The resulting message will be tainted if the original S/MIME message, the $flags, verification time (&quot;<b>setAtTime()</b>&quot;) or at least one of the provided public keys are tainted.</p> </dd> 
<dt><b>encrypt()</b></dt> 
<dd> <pre>  $encrypted_mime = $smime-&gt;encrypt($raw_mime);
  $encrypted_mime = $smime-&gt;encrypt($raw_mime, $cipher);
    </pre> <p>Encrypt a MIME message and return a S/MIME message. You can pass any $cipher string your OpenSSL library understands. Default is &quot;AES-128-CBC&quot;.</p> <p>Any headers except &quot;Content-*&quot;, &quot;MIME-*&quot; and &quot;Subject&quot; will be moved to the top-level of the MIME message. &quot;Subject&quot; header will be copied to both of the plain text part and the top-level for mail clients which can't properly handle S/MIME messages.</p> <p>The resulting message will be tainted if the original MIME message or at least one public key is tainted.</p> </dd> 
<dt><b>decrypt()</b></dt> 
<dd> <pre>  $decrypted_mime = $smime-&gt;decrypt($encrypted_mime);
    </pre> <p>Decrypt an S/MIME and return a MIME message. This method dies if it fails to decrypt it.</p> <p>The resulting message will be tainted if any of the original S/MIME message, the private key or its certificate is tainted.</p> </dd> 
<dt><b>isSigned()</b></dt> 
<dd> <pre>  $is_signed = $smime-&gt;isSigned($mime);
    </pre> <p>Return true if the given string is a signed S/MIME message. Note that if the message was encrypted after signing, this method returns false because in that case the signature is hidden in the encrypted message.</p> </dd> 
<dt><b>isEncrypted()</b></dt> 
<dd> <pre>  $is_encrypted = $smime-&gt;isEncrypted($mime);
    </pre> <p>Return true if the given string is an encrypted S/MIME message. Note that if the message was signed with non-detached signature after encryption, this method returns false because in that case the encrypted message is hidden in the signature.</p> </dd> 
<dt><b>setAtTime()</b></dt> 
<dd> <pre>  $yesterday = time - (60*60*24);
  $smime-&gt;setAtTime($yesterday);
    </pre> <p>Set the time to use for verification. Default is to use the current time. Must be an unix epoch timestamp.</p> </dd> 
<dt><b>setVerifyFlags()</b></dt> 
<dd> <pre>  $smime-&gt;setVerifyFlags(C&lt;Crypt::SMIME::CRL_CHECK&gt;);
    </pre> <p>Set flags used for verification. &quot;Crypt::SMIME::CRL_CHECK&quot; check CRL for signer certificates &quot;Crypt::SMIME::CRL_CHECK_ALL&quot; check CRL for whole certificate chain Verification fails if a required CRL is not found.</p> </dd>
</dl> <h2>FUNCTIONS</h2>
<dl> 
<dt><b>extractCertificates()</b></dt> 
<dd> <pre>  use Crypt::SMIME qw(:constants);
  @certs = @{Crypt::SMIME::extractCertificates($data)};
  @certs = @{Crypt::SMIME::extractCertificates($data, FORMAT_SMIME)};
    </pre> <p>Get all X.509 certificates (and CRLs, if any) included in S/MIME message or PKCS#7 object $data. Optional $type parameter may specify type of data: &quot;Crypt::SMIME::FORMAT_SMIME&quot; (default) for S/MIME message; &quot;Crypt::SMIME::FORMAT_ASN1&quot; for binary format; &quot;Crypt::SMIME::FORMAT_PEM&quot; for PEM format.</p> </dd> 
<dt><b>getSigners()</b></dt> 
<dd> <pre>  @certs = @{Crypt::SMIME::getSigners($data)};
  @certs = @{Crypt::SMIME::getSigners($data, $type)};
    </pre> <p>Get X.509 certificates of signers included in S/MIME message or PKCS#7 object. Optional $type parameter may specify type of data.</p> <p>Note that any public keys returned by this function are not verified. <b>check()</b> should be executed to ensure public keys are valid.</p> </dd> 
<dt><b>getCapabilities()</b></dt> 
<dd> <pre>  @caps = @{Crypt::SMIME::getCapabilities($data)};
  @caps = @{Crypt::SMIME::getCapabilities($data, $type)};
    </pre> <p>Get the S/MIME Capabilities included in S/MIME message or PKCS#7 object. Optional $type parameter may specify type of data.</p> <p>This may include both, ciphers and hash algorithms.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Copyright 2006-2014 YMIRLINK Inc. All Rights Reserved.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself</p>
<p>Bug reports and comments to: tl@tripletail.jp</p>
