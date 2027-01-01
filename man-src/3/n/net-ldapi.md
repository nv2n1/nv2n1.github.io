---
title: "Net::LDAPI(3)"
name: "net-ldapi"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-ldapi/"
description: "Net::LDAPI – use LDAP over a UNIX domain socket"
---

<p>Net::LDAPI – use LDAP over a UNIX domain socket</p> <h2>SYNOPSIS</h2>
<pre><code> use Net::LDAPI;
 $ldapi = Net::LDAPI-&gt;new('/var/run/ldapi');
 # alternate way
 use Net::LDAP;
 $ldapi = Net::LDAP-&gt;new('ldapi://');</code></pre><h2>DESCRIPTION</h2>
<p>Communicate using the LDAP protocol to a directory server using a UNIX domain socket. This mechanism is non-standard, UNIX-specific and not widely supported.</p>
<p>All the normal &quot;Net::LDAP&quot; methods can be used with a &quot;Net::LDAPI&quot; object; see Net::LDAP for details.</p> <h2>CONSTRUCTOR</h2>
<dl> 
<dt>new ( [SOCKPATH] )</dt> 
<dd>Create a new connection. SOCKPATH can optionally be specified, to specify the location of the UNIX domain socket to connect to. <p>If SOCKPATH is not given, the environment variable &quot;LDAPI_SOCK&quot; is evaluated, and if that does not exist, the value &quot;/var/run/ldapi&quot; is used.</p> <p>See &quot;new&quot; in Net::LDAP for further details.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>Net::LDAP, IO::Socket::UNIX</p> <h2>BUGS</h2>
<p>None yet.</p> <h2>AUTHOR</h2>
<p>Derrik Pates &lt;dpates@dsdk12.net&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2003-2004, Derrik Pates and Graham Barr. All rights reserved. This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
