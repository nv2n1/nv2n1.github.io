---
title: "Authen::SASL::Perl::EXTERNAL(3)"
name: "authen-sasl-perl-external"
section: "3"
letter: "a"
url: "/docs/linux/man/3-authen-sasl-perl-external/"
description: "Authen::SASL::Perl::EXTERNAL – External Authentication class"
---

<p>Authen::SASL::Perl::EXTERNAL – External Authentication class</p> <h2>VERSION</h2>
<p>version 2.2000</p> <h2>SYNOPSIS</h2>
<pre><code>  use Authen::SASL qw(Perl);
  $sasl = Authen::SASL-&gt;new(
    mechanism =&gt; 'EXTERNAL',
    callback  =&gt; {
      user =&gt; $user
    },
  );</code></pre><h2>DESCRIPTION</h2>
<p>This method implements the client part of the EXTERNAL SASL algorithm, as described in RFC 2222.</p> <h3>CALLBACK</h3>
<p>The callbacks used are:</p>
<dl> 
<dt>user</dt> 
<dd>The username to be used for authentication</dd>
</dl> <h2>SEE ALSO</h2>
<p>Authen::SASL, Authen::SASL::Perl</p> <h2>AUTHORS</h2>
<p>Software written by Graham Barr &lt;gbarr@pobox.com&gt;, documentation written by Peter Marschall &lt;peter@adpm.de&gt;.</p>
<p>Please report any bugs, or post any suggestions, to the perl-ldap mailing list &lt;perl-ldap@perl.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1998-2004 Graham Barr. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>Documentation Copyright (c) 2004 Peter Marschall. All rights reserved. This documentation is distributed, and may be redistributed, under the same terms as Perl itself.</p>
