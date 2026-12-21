---
title: "Authen::SASL::Perl(3)"
name: "authen-sasl-perl"
section: "3"
letter: "a"
url: "/docs/linux/man/3-authen-sasl-perl/"
description: "Authen::SASL::Perl – - Perl implementation of the SASL Authentication framework"
---

<p>Authen::SASL::Perl -- Perl implementation of the SASL Authentication framework</p> <h2>VERSION</h2>
<p>version 2.2000</p> <h2>SYNOPSIS</h2>
<pre><code> use Authen::SASL qw(Perl);
 $sasl = Authen::SASL-&gt;new(
   mechanism =&gt; 'CRAM-MD5 PLAIN ANONYMOUS',
   callback =&gt; {
     user =&gt; $user,
     pass =&gt; \&amp;fetch_password
   }
 );</code></pre><h2>DESCRIPTION</h2>
<p><b>Authen::SASL::Perl</b> is the pure Perl implementation of SASL mechanisms in the <b>Authen::SASL</b> framework.</p>
<p>At the time of this writing it provides the client part implementation for the following SASL mechanisms:</p>
<dl> 
<dt>ANONYMOUS</dt> 
<dd>The Anonymous SASL Mechanism as defined in RFC 2245 resp. in IETF Draft draft-ietf-sasl-anon-03.txt from February 2004 provides a method to anonymously access internet services. <p>Since it does no authentication it does not need to send any confidential information such as passwords in plain text over the network.</p> </dd> 
<dt>CRAM-MD5</dt> 
<dd>The CRAM-MD5 SASL Mechanism as defined in RFC2195 resp. in IETF Draft draft-ietf-sasl-crammd5-XX.txt offers a simple challenge-response authentication mechanism. <p>Since it is a challenge-response authentication mechanism no passwords are transferred in clear-text over the wire.</p> <p>Due to the simplicity of the protocol CRAM-MD5 is susceptible to replay and dictionary attacks, so DIGEST-MD5 should be used in preference.</p> </dd> 
<dt>DIGEST-MD5</dt> 
<dd>The DIGEST-MD5 SASL Mechanism as defined in RFC 2831 resp. in IETF Draft draft-ietf-sasl-rfc2831bis-XX.txt offers the HTTP Digest Access Authentication as SASL mechanism. <p>Like CRAM-MD5 it is a challenge-response authentication method that does not send plain text passwords over the network.</p> <p>Compared to CRAM-MD5, DIGEST-MD5 prevents chosen plaintext attacks, and permits the use of third party authentication servers, so that it is recommended to use DIGEST-MD5 instead of CRAM-MD5 when possible.</p> </dd> 
<dt>EXTERNAL</dt> 
<dd>The EXTERNAL SASL mechanism as defined in RFC 2222 allows the use of external authentication systems as SASL mechanisms.</dd> 
<dt>GSSAPI</dt> 
<dd>The GSSAPI SASL mechanism as defined in RFC 2222 resp. IETF Draft draft-ietf-sasl-gssapi-XX.txt allows using the Generic Security Service Application Program Interface [GSSAPI] KERBEROS V5 as a SASL mechanism. <p>Although GSSAPI is a general mechanism for authentication it is almost exclusively used for Kerberos 5.</p> </dd> 
<dt>LOGIN</dt> 
<dd>The LOGIN SASL Mechanism as defined in IETF Draft draft-murchison-sasl-login-XX.txt allows the combination of username and clear-text password to be used in a SASL mechanism. <p>It does not provide a security layer and sends the credentials in clear over the wire. Thus this mechanism should not be used without adequate security protection.</p> </dd> 
<dt>OAUTHBEARER</dt> 
<dd>It is one of the methods for OAuth2.0 based authentication. Instead of a password, an OAUTHBEARER string is passed in a specific format, described in RFC5801 and RFC7628 <p>It is a newer and more secure method of authentication since it relies on tokens that have a limited lifespan.</p> </dd> 
<dt>PLAIN</dt> 
<dd>The Plain SASL Mechanism as defined in RFC 2595 resp. IETF Draft draft-ietf-sasl-plain-XX.txt is another SASL mechanism that allows username and clear-text password combinations in SASL environments. <p>Like LOGIN it sends the credentials in clear over the network and should not be used without sufficient security protection.</p> </dd> 
<dt>XOAUTH2</dt> 
<dd>It is one of the methods for OAuth2.0 based authentication. It has been developed by Google but is used by other email providers like Outlook as well. Instead of a password, an XOAUTH2 string is passed in a specific format. It is documented by Google on: https://developers.google.com/workspace/gmail/imap/xoauth2-protocol <p>It is a newer and more secure method of authentication since it relies on tokens that have a limited lifespan.</p> </dd>
</dl>
<p>As for server support, only <i>PLAIN</i>, <i>LOGIN</i> and <i>DIGEST-MD5</i> are supported at the time of this writing.</p>
<p>&quot;server_new&quot; OPTIONS is a hashref that is only relevant for <i>DIGEST-MD5</i> for now and it supports the following options:</p>
<dl> 
<dt>- no_integrity</dt> 
<dd></dd> 
<dt>- no_confidentiality</dt> 
<dd></dd>
</dl>
<p>which configures how the security layers are negotiated with the client (or rather imposed to the client).</p> <h2>SEE ALSO</h2>
<p>Authen::SASL, Authen::SASL::Perl::ANONYMOUS, Authen::SASL::Perl::CRAM_MD5, Authen::SASL::Perl::DIGEST_MD5, Authen::SASL::Perl::EXTERNAL, Authen::SASL::Perl::GSSAPI, Authen::SASL::Perl::LOGIN, Authen::SASL::Perl::OAUTHBEARER, Authen::SASL::Perl::PLAIN, Authen::SASL::Perl::XOAUTH2</p> <h2>AUTHOR</h2>
<p>Peter Marschall &lt;peter@adpm.de&gt;</p> <h2>CONTRIBUTORS</h2>
<p>Aditya Garg &lt;gargaditya08@live.com&gt;</p>
<p>Robert Rothenberg</p>
<p>Please report any bugs, or post any suggestions, to the perl-ldap mailing list &lt;perl-ldap@perl.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004-2006 Peter Marschall.</p>
<p>Copyright (c) 2025 Aditya Garg.</p>
<p>All rights reserved. This document is distributed, and may be redistributed, under the same terms as Perl itself.</p>
