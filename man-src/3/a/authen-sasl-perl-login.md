---
title: "Authen::SASL::Perl::LOGIN(3)"
name: "authen-sasl-perl-login"
section: "3"
letter: "a"
url: "/docs/linux/man/3-authen-sasl-perl-login/"
description: "Authen::SASL::Perl::LOGIN – Login Authentication class"
---

<p>Authen::SASL::Perl::LOGIN – Login Authentication class</p> <h2>VERSION</h2>
<p>version 2.2000</p> <h2>SYNOPSIS</h2>
<pre><code>  use Authen::SASL qw(Perl);
  $sasl = Authen::SASL-&gt;new(
    mechanism =&gt; 'LOGIN',
    callback  =&gt; {
      user =&gt; $user,
      pass =&gt; $pass
    },
  );</code></pre><h2>DESCRIPTION</h2>
<p>This method implements the client and server part of the LOGIN SASL algorithm, as described in IETF Draft draft-murchison-sasl-login-XX.txt.</p> <h3>CALLBACK</h3>
<p>The callbacks used are:</p>
<p><i>Client</i></p>
<dl> 
<dt>user</dt> 
<dd>The username to be used for authentication</dd> 
<dt>pass</dt> 
<dd>The user's password to be used for authentication</dd>
</dl>
<p><i>Server</i></p>
<dl> 
<dt>getsecret(username)</dt> 
<dd>returns the password associated with &quot;username&quot;</dd> 
<dt>checkpass(username, password)</dt> 
<dd>returns true and false depending on the validity of the credentials passed in arguments.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Authen::SASL, Authen::SASL::Perl</p> <h2>AUTHORS</h2>
<p>Software written by Graham Barr &lt;gbarr@pobox.com&gt;, documentation written by Peter Marschall &lt;peter@adpm.de&gt;. Server support by Yann Kerherve &lt;yannk@cpan.org&gt;</p>
<p>Please report any bugs, or post any suggestions, to the perl-ldap mailing list &lt;perl-ldap@perl.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2002-2004 Graham Barr. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>Documentation Copyright (c) 2004 Peter Marschall. All rights reserved. This documentation is distributed, and may be redistributed, under the same terms as Perl itself.</p>
<p>Server support Copyright (c) 2009 Yann Kerherve. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
