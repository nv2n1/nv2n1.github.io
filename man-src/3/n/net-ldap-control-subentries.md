---
title: "Net::LDAP::Control::Subentries(3)"
name: "net-ldap-control-subentries"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-ldap-control-subentries/"
description: "Net::LDAP::Control::Subentries – LDAPv3 Subentries control object"
---

<p>Net::LDAP::Control::Subentries – LDAPv3 Subentries control object</p> <h2>SYNOPSIS</h2>
<pre><code> use Net::LDAP;
 use Net::LDAP::Control::Subentries;
 $ldap = Net::LDAP-&gt;new( "ldap.mydomain.eg" );
 $subentries = Net::LDAP::Control::Subentries-&gt;new( visibility =&gt; 1 );
 $msg = $ldap-&gt;search( base =&gt; 'dc=sub,dc=mydomain,dc=eg",
                       filter =&gt; '(objectclass=*)',
                       attrs =&gt; [ qw/1.1/ ],
                       control =&gt; [ $subentries ] );
 die "error: ",$msg-&gt;code(),": ",$msg-&gt;error()  if ($msg-&gt;code());</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Net::LDAP::Control::Subentries&quot; provides an interface for the creation and manipulation of objects that represent the &quot;Subentries&quot; control as described by RFC 3672.</p>
<p>This control, for which no corresponding response control exists, is appropriate for LDAP search operations only.</p>
<p>In absence of this control, subentries are visible only to LDAP search requests with &quot;scope =&gt; 'base'&quot;, but not to searches with any other &quot;scope&quot; value.</p> <h2>CONSTRUCTOR ARGUMENTS</h2>
<p>In addition to the constructor arguments described in Net::LDAP::Control the following are provided:</p>
<dl> 
<dt>visibility</dt> 
<dd>A Boolean value indicating the visibility of subentries or regular entries. <p>The value &quot;TRUE&quot; indicates that subentries are visible and normal entries are not; the value &quot;FALSE&quot; indicates that normal entries are visible and subentries are not.</p> </dd>
</dl> <h2>METHODS</h2>
<p>As with Net::LDAP::Control each constructor argument described above is also available as a method on the object which will return the current value for the attribute if called without an argument, and set a new value for the attribute if called with an argument.</p> <h2>SEE ALSO</h2>
<p>Net::LDAP, Net::LDAP::Control,</p> <h2>AUTHOR</h2>
<p>Peter Marschall &lt;peter@adpm.de&gt;.</p>
<p>Please report any bugs, or post any suggestions, to the perl-ldap mailing list &lt;perl-ldap@perl.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2020 Peter Marschall. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
