---
title: "Authen::SASL::Perl::ANONYMOUS(3)"
name: "authen-sasl-perl-anonymous"
section: "3"
letter: "a"
url: "/docs/linux/man/3-authen-sasl-perl-anonymous/"
description: "Authen::SASL::Perl::ANONYMOUS – Anonymous Authentication class"
---

<p>Authen::SASL::Perl::ANONYMOUS – Anonymous Authentication class</p> <h2>VERSION</h2>
<p>version 2.2000</p> <h2>SYNOPSIS</h2>
<pre><code>  use Authen::SASL qw(Perl);
  $sasl = Authen::SASL-&gt;new(
    mechanism =&gt; 'ANONYMOUS',
    callback  =&gt; {
      authname =&gt; $mailaddress
    },
  );</code></pre><h2>DESCRIPTION</h2>
<p>This method implements the client part of the ANONYMOUS SASL algorithm, as described in RFC 2245 resp. in IETF Draft draft-ietf-sasl-anon-XX.txt.</p> <h3>CALLBACK</h3>
<p>The callbacks used are:</p>
<dl> 
<dt>authname</dt> 
<dd>email address or UTF-8 encoded string to be used as trace information for the server</dd>
</dl> <h2>SEE ALSO</h2>
<p>Authen::SASL, Authen::SASL::Perl</p> <h2>AUTHORS</h2>
<p>Software written by Graham Barr &lt;gbarr@pobox.com&gt;, documentation written by Peter Marschall &lt;peter@adpm.de&gt;.</p>
<p>Please report any bugs, or post any suggestions, to the perl-ldap mailing list &lt;perl-ldap@perl.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2002-2004 Graham Barr. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>Documentation Copyright (c) 2004 Peter Marschall. All rights reserved. This documentation is distributed, and may be redistributed, under the same terms as Perl itself.</p>
