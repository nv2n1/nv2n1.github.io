---
title: "Net::LDAP::Control::Assertion(3)"
name: "net-ldap-control-assertion"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-ldap-control-assertion/"
description: "Net::LDAP::Control::Assertion – LDAPv3 Assertion Control"
---

<p>Net::LDAP::Control::Assertion – LDAPv3 Assertion Control</p> <h2>SYNOPSIS</h2>
<pre><code> use Net::LDAP;
 use Net::LDAP::Control::Assertion;
 $ldap = Net::LDAP-&gt;new( "ldap.mydomain.eg" );
 $assert = Net::LDAP::Control::Assertion-&gt;new( assertion =&gt; '(sn=Jensen)' );
 my $mesg = $ldap-&gt;modify( "cn=Barbara Jensen, o=University of Michigan, c=US",
                           replace =&gt; { givenName =&gt; "Babs" },
                           control =&gt; $assert );</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Net::LDAP::Control::Assertion&quot; provides an interface for the creation and manipulation of objects that represent the &quot;Assertion Control&quot; as described by RFC 4528.</p>
<p>The &quot;Assertion Control&quot; allows the client to specify a condition, an assertion, that must be TRUE for the operation to be processed normally. Otherwise, the operation is not performed. For instance, the control can be used with the Modify operation to perform atomic &quot;test and set&quot; and &quot;test and clear&quot; operations.</p>
<p>The control is appropriate for both LDAP interrogation and update operations, including Add, Compare, Delete, Modify, ModifyDN (rename), and Search.</p> <h2>CONSTRUCTOR ARGUMENTS</h2>
<p>In addition to the constructor arguments described in Net::LDAP::Control the following are provided.</p>
<dl> 
<dt>assertion =&gt; FILTER</dt> 
<dd>A filter specifying the assertion that must evaluate to TRUE in order to make the operation process normally.</dd>
</dl> <h2>METHODS</h2>
<p>As with Net::LDAP::Control each constructor argument described above is also available as a method on the object which will return the current value for the attribute if called without an argument, and set a new value for the attribute if called with an argument.</p> <h2>SEE ALSO</h2>
<p>Net::LDAP, Net::LDAP::Control, http://www.ietf.org/rfc/rfc4528.txt</p> <h2>AUTHOR</h2>
<p>Peter Marschall &lt;peter@adpm.de&gt;</p>
<p>Please report any bugs, or post any suggestions, to the perl-ldap mailing list &lt;perl-ldap@perl.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2011 Peter Marschall. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
