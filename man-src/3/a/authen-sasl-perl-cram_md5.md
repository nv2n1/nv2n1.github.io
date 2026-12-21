---
title: "Authen::SASL::Perl::CRAM_MD5(3)"
name: "authen-sasl-perl-cram_md5"
section: "3"
letter: "a"
url: "/docs/linux/man/3-authen-sasl-perl-cram_md5/"
description: "Authen::SASL::Perl::CRAM_MD5 – (DEPRECATED) CRAM MD5 Authentication class"
---

<p>Authen::SASL::Perl::CRAM_MD5 – (DEPRECATED) CRAM MD5 Authentication class</p> <h2>VERSION</h2>
<p>version 2.2000</p> <h2>SYNOPSIS</h2>
<pre><code>  use Authen::SASL qw(Perl);
  $sasl = Authen::SASL-&gt;new(
    mechanism =&gt; 'CRAM-MD5',
    callback  =&gt; {
      user =&gt; $user,
      pass =&gt; $pass
    },
  );</code></pre><h2>DESCRIPTION</h2>
<p>This method implements the client part of the CRAM-MD5 SASL algorithm, as described in RFC 2195 resp. in IETF Draft draft-ietf-sasl-crammd5-XX.txt.</p>
<p>Please note that this mechanism has been moved to the &quot;LIMITED&quot; use section of the mechanism registry &lt;https://www.iana.org/assignments/sasl-mechanisms/sasl-mechanisms.xhtml&gt; and is effectively deprecated per RFC8314 &lt;https://www.rfc-editor.org/rfc/rfc8314.html&gt; (see section 5; security considerations).</p> <h3>CALLBACK</h3>
<p>The callbacks used are:</p>
<dl> 
<dt>user</dt> 
<dd>The username to be used for authentication</dd> 
<dt>pass</dt> 
<dd>The user's password to be used for authentication</dd>
</dl> <h2>SEE ALSO</h2>
<p>Authen::SASL, Authen::SASL::Perl</p> <h2>AUTHORS</h2>
<p>Software written by Graham Barr &lt;gbarr@pobox.com&gt;, documentation written by Peter Marschall &lt;peter@adpm.de&gt;.</p>
<p>Please report any bugs, or post any suggestions, to the perl-ldap mailing list &lt;perl-ldap@perl.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2002-2004 Graham Barr. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>Documentation Copyright (c) 2004 Peter Marschall. All rights reserved. This documentation is distributed, and may be redistributed, under the same terms as Perl itself.</p>
