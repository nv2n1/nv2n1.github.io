---
title: "Net::LDAP::Extension::WhoAmI(3)"
name: "net-ldap-extension-whoami"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-ldap-extension-whoami/"
description: "Net::LDAP::Extension::WhoAmI – LDAP \"Who am I?\" Operation"
---

<p>Net::LDAP::Extension::WhoAmI – LDAP &quot;Who am I?&quot; Operation</p> <h2>SYNOPSIS</h2>
<pre><code> use Net::LDAP;
 use Net::LDAP::Extension::WhoAmI;
 $ldap = Net::LDAP-&gt;new( "ldap.mydomain.eg" );
 $ldap-&gt;bind('cn=Joe User,cn=People,dc=example,dc=com",
             password =&gt; 'secret');
 $mesg = $ldap-&gt;who_am_i();
 die "error: ", $mesg-&gt;code(), ": ", $mesg-&gt;error()  if ($mesg-&gt;code());
 print "you are bound with authzId ", $mesg-&gt;response(), "\n";</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Net::LDAP::Extension::WhoAmI&quot; implements the &quot;Who am I?&quot; extended LDAPv3 operation as described in RFC 4532.</p>
<p>It implements no object by itself but extends the Net::LDAP object by another method:</p> <h2>METHODS</h2>
<dl> 
<dt>who_am_i</dt> 
<dd>Obtain the authorization identity which the server has associated with the user or application entity.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Net::LDAP, Net::LDAP::Extension</p> <h2>AUTHOR</h2>
<p>Norbert Klasen &lt;norbert.klasen@avinci.de&gt;,</p>
<p>Please report any bugs, or post any suggestions, to the perl-ldap mailing list &lt;perl-ldap@perl.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2002-2004 Graham Barr. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
