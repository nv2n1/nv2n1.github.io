---
title: "Net::LDAP::Control::ProxyAuth(3)"
name: "net-ldap-control-proxyauth"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-ldap-control-proxyauth/"
description: "Net::LDAP::Control::ProxyAuth – LDAPv3 Proxy Authorization control object"
---

<p>Net::LDAP::Control::ProxyAuth – LDAPv3 Proxy Authorization control object</p> <h2>SYNOPSIS</h2>
<pre><code> use Net::LDAP;
 use Net::LDAP::Control::ProxyAuth;
 $ldap = Net::LDAP-&gt;new( "ldap.mydomain.eg" );
 $auth = Net::LDAP::Control::ProxyAuth-&gt;new( authzID =&gt; 'dn:cn=me,ou=people,o=myorg.com' );
 @args = ( base     =&gt; "cn=subnets,cn=sites,cn=configuration,$BASE_DN",
           scope    =&gt; "subtree",
           filter   =&gt; "(objectClass=subnet)",
           callback =&gt; \&amp;process_entry, # Call this sub for each entry
           control  =&gt; [ $auth ],
 );
 while (1) {
   # Perform search
   my $mesg = $ldap-&gt;search( @args );
   # Only continue on LDAP_SUCCESS
   $mesg-&gt;code and last;
 }</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Net::LDAP::Control::ProxyAuth&quot; provides an interface for the creation and manipulation of objects that represent the &quot;Proxy Authorization Control&quot; as described by RFC 4370.</p>
<p>It allows a client to be bound to an LDAP server with its own identity, but to perform operations on behalf of another user, the &quot;authzID&quot;.</p>
<p>With the exception of any extension that causes a change in authentication, authorization or data confidentiality, a single &quot;Proxy Authorization Control&quot; may be included in any search, compare, modify, add, delete, or moddn or extended operation.</p>
<p>As required by the RFC, the criticality of this control is automatically set to TRUE in order to protect clients from submitting requests with other identities than they intend to.</p> <h2>CONSTRUCTOR ARGUMENTS</h2>
<p>In addition to the constructor arguments described in Net::LDAP::Control the following are provided.</p>
<dl> 
<dt>authzID</dt> 
<dd>The authzID that is required. This is the identity we are requesting operations to use.</dd> 
<dt>proxyDN</dt> 
<dd>In early versions of the drafts to RFC 4370, draft-weltman-ldapv3-proxy-XX.txt, the value in the control and thus the constructor argument was a DN and was called &quot;proxyDN&quot;. It served the same purpose as &quot;authzID&quot; in recent versions of &quot;proxyAuthorization&quot; control.</dd>
</dl>
<p><b>Please note:</b> Unfortunately the OID and the encoding or the &quot;Proxy Authorization Control&quot; changed significantly between early versions of draft-weltman-ldapv3-proxy-XX.txt and the final RFC. Net::LDAP::Control::ProxyAuth tries to cope with that situation and changes the OID and encoding used depending on the constructor argument.</p>
<p>With &quot;proxyDN&quot; as constructor argument the old OID and encoding are used, while with &quot;authzID&quot; as constructor argument the new OID and encoding are used. Using this logic servers supporting either OID can be handled correctly.</p> <h2>METHODS</h2>
<p>As with Net::LDAP::Control each constructor argument described above is also available as a method on the object which will return the current value for the attribute if called without an argument, and set a new value for the attribute if called with an argument.</p> <h2>SEE ALSO</h2>
<p>Net::LDAP, Net::LDAP::Control,</p> <h2>AUTHORS</h2>
<p>Olivier Dubois, Swift sa/nv based on Net::LDAP::Control::Page from Graham Barr &lt;gbarr@pobox.com&gt;. Peter Marschall &lt;peter@adpm.de&gt; added authzID extensions based on ideas from Graham Barr &lt;gbarr@pobox.com&gt;.</p>
<p>Please report any bugs, or post any suggestions, to the perl-ldap mailing list &lt;perl-ldap@perl.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2001-2004 Graham Barr. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
