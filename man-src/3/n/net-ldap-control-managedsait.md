---
title: "Net::LDAP::Control::ManageDsaIT(3)"
name: "net-ldap-control-managedsait"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-ldap-control-managedsait/"
description: "Net::LDAP::Control::ManageDsaIT – LDAPv3 Manage DSA-IT control object"
---

<p>Net::LDAP::Control::ManageDsaIT – LDAPv3 Manage DSA-IT control object</p> <h2>SYNOPSIS</h2>
<pre><code> use Net::LDAP;
 use Net::LDAP::Control::ManageDsaIT;
 $ldap = Net::LDAP-&gt;new( "ldap.mydomain.eg" );
 $manage = Net::LDAP::Control::ManageDsaIT-&gt;new( critical =&gt; 1 );
 $msg = $ldap-&gt;modify( 'dc=sub,dc=mydomain,dc=eg",
                       changes =&gt; [
                         delete =&gt; { ref =&gt; 'ldap://ldap2/dc=sub,dc=mydom,dc=eg' },
                         add =&gt; { ref =&gt; 'ldap://ldap3/dc=sub,dc=mydom,dc=eg' } ],
                       control  =&gt; [ $manage ] );
 die "error: ",$msg-&gt;code(),": ",$msg-&gt;error()  if ($msg-&gt;code());</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Net::LDAP::Control::ManageDsaIT&quot; provides an interface for the creation and manipulation of objects that represent the &quot;ManageDsaIT&quot; control as described by RFC 3296.</p>
<p>It allows the manipulation of referral and other special objects as normal entries.</p>
<p>The control is appropriate for LDAP search, compare and all update requests, including add, delete, modify, and modifyDN (rename) [RFC4511].</p>
<p>Its criticality may be TRUE or FALSE; it has no value.</p> <h2>CONSTRUCTOR ARGUMENTS</h2>
<p>Since the &quot;ManageDsaIT&quot; control does not have any values, only the constructor arguments described in Net::LDAP::Control are supported</p> <h2>METHODS</h2>
<p>As there are no additional values in the control, only the methods in Net::LDAP::Control are available for &quot;Net::LDAP::Control::ManageDsaIT&quot; objects.</p> <h2>SEE ALSO</h2>
<p>Net::LDAP, Net::LDAP::Control,</p> <h2>AUTHOR</h2>
<p>Peter Marschall &lt;peter@adpm.de&gt;.</p>
<p>Please report any bugs, or post any suggestions, to the perl-ldap mailing list &lt;perl-ldap@perl.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004 Peter Marschall. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
