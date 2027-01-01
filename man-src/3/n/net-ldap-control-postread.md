---
title: "Net::LDAP::Control::PostRead(3)"
name: "net-ldap-control-postread"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-ldap-control-postread/"
description: "Net::LDAP::Control::PostRead – LDAPv3 Post-Read control object"
---

<p>Net::LDAP::Control::PostRead – LDAPv3 Post-Read control object</p> <h2>SYNOPSIS</h2>
<pre><code> use Net::LDAP;
 use Net::LDAP::Control::PostRead;
 use Net::LDAP::Constant qw( LDAP_CONTROL_POSTREAD LDAP_SUCCESS );
 $ldap = Net::LDAP-&gt;new( "ldap.mydomain.eg" );
 $postread = Net::LDAP::Control::PostRead-&gt;new( attrs =&gt; [ qw/givenName/ ] );
 my $mesg = $ldap-&gt;modify( "cn=Barbara Jensen, o=University of Michigan, c=US",
                           replace =&gt; { givenName =&gt; "Babs" },
                           control =&gt; $postread );
 if ($mesg-&gt;code eq LDAP_SUCCESS) {
   my ($afterwards) = $mesg-&gt;control( LDAP_CONTROL_PREREAD );
   my $entry = $afterwards ? $afterwards-&gt;entry() : undef;
   if ($entry) {
     print "givenName changed to '" .
           join("', '", $entry-&gt;get_value(givenName") .
           "' to 'Babs'\n");
   }
 }</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Net::LDAP::Control::PostRead&quot; provides an interface for the creation and manipulation of objects that represent the &quot;Post-Read Controls&quot; as described by RFC 4527.</p>
<p>In modification operations, the &quot;Post-Read request control&quot; indicates to the server that a copy of the modified entry after the update is to be returned. After the successful completion of the operation, the accompanying &quot;Post-Read response control&quot; allows one to retrieve the updated value from the server's response.</p>
<p>One use case of this control may be to obtain values of operational attributes, such as the &quot;entryUUID&quot; and &quot;modifyTimestamp&quot; attributes, updated by the server as part of the update operation.</p> <h2>CONSTRUCTOR ARGUMENTS</h2>
<p>In addition to the constructor arguments described in Net::LDAP::Control the following are provided.</p>
<dl> 
<dt>attrs =&gt; [ ATTR, ... ]</dt> 
<dd>A list of attributes to be returned in the entry returned in the response control. <p>If absent, all attributes are returned.</p> <p>Operational attributes may be included in the list by explicitly asking for them or by using special &quot;+&quot; feature (provided the server supports this feature).</p> </dd>
</dl> <h2>METHODS</h2>
<p>As with Net::LDAP::Control each constructor argument described above is also available as a method on the object which will return the current value for the attribute if called without an argument, and set a new value for the attribute if called with an argument.</p>
<p>In addition to these methods, the control also supports the following method:</p>
<dl> 
<dt>entry ()</dt> 
<dd>Returns the entry from the response control in the response message to the LDAP request that contained the request control. <p>The result is either a Net::LDAP::Entry object or undefined.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>Net::LDAP, Net::LDAP::Control, http://www.ietf.org/rfc/rfc4527.txt</p> <h2>AUTHOR</h2>
<p>Peter Marschall &lt;peter@adpm.de&gt;</p>
<p>Please report any bugs, or post any suggestions, to the perl-ldap mailing list &lt;perl-ldap@perl.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2008,2011 Peter Marschall. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
