---
title: "Net::LDAPS(3)"
name: "net-ldaps"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-ldaps/"
description: "Net::LDAPS – use LDAP over an SSL connection"
---

<p>Net::LDAPS – use LDAP over an SSL connection</p> <h2>SYNOPSIS</h2>
<pre><code> use Net::LDAPS;
 $ldaps = Net::LDAPS-&gt;new('myhost.example.com',
                          port =&gt; '10000',
                          verify =&gt; 'require',
                          capath =&gt; '/usr/local/cacerts/');
 # alternate way
 use Net::LDAP;
 $ldaps = Net::LDAP-&gt;new('ldaps://myhost.example.com:10000',
                         verify =&gt; 'require',
                         capath =&gt; '/usr/local/cacerts/');</code></pre><h2>DESCRIPTION</h2>
<p>Communicate using the LDAP protocol to a directory server using an encrypted (SSL) network connection. This mechanism is non-standard but widely supported; consider using LDAPv3 with the standard TLS extension if possible (many servers do not support it yet.) See &quot;start_tls&quot; in Net::LDAP.</p>
<p>All the normal &quot;Net::LDAP&quot; methods can be used with a &quot;Net::LDAPS&quot; object; see Net::LDAP for details.</p> <h2>CONSTRUCTOR</h2>
<dl> 
<dt>new ( HOST [, OPTIONS ] )</dt> 
<dd>Create a new connection. HOST is the hostname to contact. OPTIONS is a number of key/value pairs. See &quot;new&quot; in Net::LDAP for details.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Net::LDAP, IO::Socket::SSL</p> <h2>BUGS</h2>
<p>You cannot have more than one LDAPS connection at any one time, due to restrictions in the underlying Net::SSLeay code.</p> <h2>AUTHOR</h2>
<p>Chris Ridd &lt;chris.ridd@isode.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2000-2004, Chris Ridd and Graham Barr. All rights reserved. This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
