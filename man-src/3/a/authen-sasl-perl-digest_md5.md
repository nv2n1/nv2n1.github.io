---
title: "Authen::SASL::Perl::DIGEST_MD5(3)"
name: "authen-sasl-perl-digest_md5"
section: "3"
letter: "a"
url: "/docs/linux/man/3-authen-sasl-perl-digest_md5/"
description: "Authen::SASL::Perl::DIGEST_MD5 – (DEPRECATED) Digest MD5 Authentication class"
---

<p>Authen::SASL::Perl::DIGEST_MD5 – (DEPRECATED) Digest MD5 Authentication class</p> <h2>VERSION</h2>
<p>version 2.2000</p> <h2>SYNOPSIS</h2>
<pre><code>  use Authen::SASL qw(Perl);
  $sasl = Authen::SASL-&gt;new(
    mechanism =&gt; 'DIGEST-MD5',
    callback  =&gt; {
      user =&gt; $user, 
      pass =&gt; $pass,
      serv =&gt; $serv
    },
  );</code></pre><h2>DESCRIPTION</h2>
<p>This method implements the client and server parts of the DIGEST-MD5 SASL algorithm, as described in RFC 2831.</p>
<p>Please note that this mechanism has been moved to the &quot;OBSOLETE&quot; section of the mechanism registry &lt;https://www.iana.org/assignments/sasl-mechanisms/sasl-mechanisms.xhtml&gt; as per RFC6331 &lt;https://www.rfc-editor.org/rfc/rfc6331.html&gt;.</p> <h3>CALLBACK</h3>
<p>The callbacks used are:</p>
<p><i>client</i></p>
<dl> 
<dt>authname</dt> 
<dd>The authorization id to use after successful authentication</dd> 
<dt>user</dt> 
<dd>The username to be used in the response</dd> 
<dt>pass</dt> 
<dd>The password to be used to compute the response.</dd> 
<dt>serv</dt> 
<dd>The service name when authenticating to a replicated service</dd> 
<dt>realm</dt> 
<dd>The authentication realm when overriding the server-provided default. If not given the server-provided value is used. <p>The callback will be passed the list of realms that the server provided in the initial response.</p> </dd>
</dl>
<p><i>server</i></p>
<dl> 
<dt>realm</dt> 
<dd>The default realm to provide to the client</dd> 
<dt>getsecret(username, realm, authzid)</dt> 
<dd>returns the password associated with &quot;username&quot; and &quot;realm&quot;</dd>
</dl> <h3>PROPERTIES</h3>
<p>The properties used are:</p>
<dl> 
<dt>maxbuf</dt> 
<dd>The maximum buffer size for receiving cipher text</dd> 
<dt>minssf</dt> 
<dd>The minimum SSF value that should be provided by the SASL security layer. The default is 0</dd> 
<dt>maxssf</dt> 
<dd>The maximum SSF value that should be provided by the SASL security layer. The default is 2**31</dd> 
<dt>externalssf</dt> 
<dd>The SSF value provided by an underlying external security layer. The default is 0</dd> 
<dt>ssf</dt> 
<dd>The actual SSF value provided by the SASL security layer after the SASL authentication phase has been completed. This value is read-only and set by the implementation after the SASL authentication phase has been completed.</dd> 
<dt>maxout</dt> 
<dd>The maximum plaintext buffer size for sending data to the peer. This value is set by the implementation after the SASL authentication phase has been completed and a SASL security layer is in effect.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Authen::SASL, Authen::SASL::Perl</p> <h2>AUTHORS</h2>
<p>Graham Barr, Djamel Boudjerda (NEXOR), Paul Connolly, Julian Onions (NEXOR), Yann Kerherve.</p>
<p>Please report any bugs, or post any suggestions, to the perl-ldap mailing list &lt;perl-ldap@perl.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2003-2009 Graham Barr, Djamel Boudjerda, Paul Connolly, Julian Onions, Nexor, Peter Marschall and Yann Kerherve. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
