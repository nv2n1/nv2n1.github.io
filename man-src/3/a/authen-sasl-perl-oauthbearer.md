---
title: "Authen::SASL::Perl::OAUTHBEARER(3)"
name: "authen-sasl-perl-oauthbearer"
section: "3"
letter: "a"
url: "/docs/linux/man/3-authen-sasl-perl-oauthbearer/"
description: "Authen::SASL::Perl::OAUTHBEARER – OAUTHBEARER Authentication class"
---

<p>Authen::SASL::Perl::OAUTHBEARER – OAUTHBEARER Authentication class</p> <h2>VERSION</h2>
<p>version 2.2000</p> <h2>SYNOPSIS</h2>
<pre><code>  use Authen::SASL qw(Perl);
  $sasl = Authen::SASL-&gt;new(
    mechanism =&gt; 'OAUTHBEARER',
    callback  =&gt; {
      user =&gt; $user,
      host =&gt; $hostname, #optional
      port =&gt; $port, #optional
      pass =&gt; $access_token
    },
  );</code></pre><h2>DESCRIPTION</h2>
<p>This module implements the client side of the OAUTHBEARER SASL mechanism, which is used for OAuth 2.0-based authentication.</p> <h3>CALLBACK</h3>
<p>The callbacks used are:</p>
<p><i>Client</i></p>
<dl> 
<dt>user</dt> 
<dd>The username to be used for authentication.</dd> 
<dt>host</dt> 
<dd>The hostname to which the client will connect to. It is optional and can be omitted.</dd> 
<dt>port</dt> 
<dd>The destination port that the client will connect to. It should be a decimal positive integer string without leading zeros. It is optional and can be omitted.</dd> 
<dt>pass</dt> 
<dd>The OAuth 2.0 access token to be used for authentication.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Authen::SASL, Authen::SASL::Perl</p> <h2>AUTHORS</h2>
<p>Written by Aditya Garg and Julian Swagemakers.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2025 Aditya Garg.</p>
<p>Copyright (c) 2025 Julian Swagemakers.</p>
<p>All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
