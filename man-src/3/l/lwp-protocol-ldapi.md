---
title: "LWP::Protocol::ldapi(3)"
name: "lwp-protocol-ldapi"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lwp-protocol-ldapi/"
description: "LWP::Protocol::ldapi – Provide LDAPI support for LWP::UserAgent"
---

<p>LWP::Protocol::ldapi – Provide LDAPI support for LWP::UserAgent</p> <h2>SYNOPSIS</h2>
<pre><code>  use LWP::UserAgent;
  use MIME::Base64;
  $ua = LWP::UserAgent-&gt;new();
  $res = $ua-&gt;get('ldapi:///' .
                  'o=University%20of%20Michigan,c=US??sub?(cn=Babs%20Jensen)',
                  Authorization =&gt; 'Basic '.encode_Base64('cn=John Doe:secret')):</code></pre><h2>DESCRIPTION</h2>
<p>The LWP::Protocol::ldapi module provides support for using <i>ldapi</i> schemed URLs with LWP. This module is a plug-in to the LWP protocol handling, so you don't use it directly.</p> <h2>SEE ALSO</h2>
<p>LWP::Protocol::ldap, LWP::Protocol::ldaps</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2012 Peter Marschall. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
