---
title: "LWP::Protocol::ldaps(3)"
name: "lwp-protocol-ldaps"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lwp-protocol-ldaps/"
description: "LWP::Protocol::ldaps – Provide LDAPS support for LWP::UserAgent"
---

<p>LWP::Protocol::ldaps – Provide LDAPS support for LWP::UserAgent</p> <h2>SYNOPSIS</h2>
<pre><code>  use LWP::UserAgent;
  $ua = LWP::UserAgent-&gt;new();
  $res = $ua-&gt;get('ldaps://ldap.example.com/' .
                  'o=University%20of%20Michigan,c=US??sub?(cn=Babs%20Jensen)',
                  Accept =&gt; 'text/ldif'):</code></pre><h2>DESCRIPTION</h2>
<p>The LWP::Protocol::ldaps module provides support for using <i>ldaps</i> schemed URLs with LWP. This module is a plug-in to the LWP protocol handling, so you don't use it directly.</p> <h2>SEE ALSO</h2>
<p>LWP::Protocol::ldap, LWP::Protocol::ldapi</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2012 Peter Marschall. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
