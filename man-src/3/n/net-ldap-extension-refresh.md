---
title: "Net::LDAP::Extension::Refresh(3)"
name: "net-ldap-extension-refresh"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-ldap-extension-refresh/"
description: "Net::LDAP::Extension::Refresh – LDAPv3 Refresh extension object (RFC 2589)"
---

<p>Net::LDAP::Extension::Refresh – LDAPv3 Refresh extension object (RFC 2589)</p> <h2>SYNOPSIS</h2>
<pre><code> use Net::LDAP;
 use Net::LDAP::Extension::Refresh;
 $ldap = Net::LDAP-&gt;new('localhost');
 $ldap-&gt;bind('cn=admin,dc=example,dc=com', password =&gt; 'password');
 $mesg = $ldap-&gt;refresh(entryName =&gt; 'cn=dynamic,dc=example,dc=com',
        requestTtl =&gt; 100);
 die "error :", $mesg-&gt;code(), ": ", $mesg-&gt;error()  if ($mesg-&gt;code());
 print "TTL changed to ", $mesg-&gt;get_ttl(), "\n";</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Net::LDAP::Extension::Refresh&quot; implements the &quot;Refresh&quot; extended LDAPv3 operation as described in RFC 2589</p>
<p>It implements no object by itself but extends the Net::LDAP object by another method:</p> <h2>METHODS</h2>
<dl> 
<dt>refresh ( OPTIONS )</dt> 
<dd>Send a refresh operation for an object. <p>OPTIONS is a list of key/value pairs. The following keys are recognized:</p> </dd>
</dl> <dl> 
<dt>entryName</dt> 
<dd>This option contains the object to refresh. It must be a DN.</dd> 
<dt>requestTtl</dt> 
<dd>This option contains the TTL in seconds requested. The server may choose to set another value as stated in RFC 2589</dd>
</dl> 
<dl> 
<dt>get_ttl ( )</dt> 
<dd>Return the TTL set by the server during the previous &quot;refresh&quot; call. <p>This method is a method of the Net::LDAP::Message response object returned in reply to &quot;refresh()&quot; in case the &quot;refresh()&quot; call succeeded.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>Net::LDAP, Net::LDAP::Extension</p> <h2>AUTHOR</h2>
<p>Etienne Bagnoud &lt;etienne.bagnoud@irovision.ch&gt; Adapted from Graham Barr Net::LDAP::Extension::SetPassword Documentation adapted from Peter Marschall Net::LDAP::Extension::SetPassword</p>
<p>Please report any bugs, or post any suggestions, to the perl-ldap mailing list &lt;perl-ldap@perl.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2010 Etienne Bagnoud. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
