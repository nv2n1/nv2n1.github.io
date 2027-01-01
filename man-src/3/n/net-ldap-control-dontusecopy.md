---
title: "Net::LDAP::Control::DontUseCopy(3)"
name: "net-ldap-control-dontusecopy"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-ldap-control-dontusecopy/"
description: "Net::LDAP::Control::DontUseCopy – LDAPv3 Don't Use Copy control object"
---

<p>Net::LDAP::Control::DontUseCopy – LDAPv3 Don't Use Copy control object</p> <h2>SYNOPSIS</h2>
<pre><code> use Net::LDAP;
 use Net::LDAP::Control::DontUseCopy;
 $ldap = Net::LDAP-&gt;new( "ldap.mydomain.eg" );
 $nocopy = Net::LDAP::Control::DontUseCopy-&gt;new( critical =&gt; 1 );
 $msg = $ldap-&gt;search( base =&gt; 'o=University of Michigan,c=US',
                       filter =&gt; '(cn=Barbara Jensen)'
                       control  =&gt; [ $nocopy ] );
 die "error: ",$msg-&gt;code(),": ",$msg-&gt;error()  if ($msg-&gt;code());</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Net::LDAP::Control::DontUseCopy&quot; provides an interface for the creation and manipulation of objects that represent the &quot;DontUseCopy&quot; control as described by RFC 6171.</p>
<p>It allows the client to specify that copied information should not be used in providing the service.</p>
<p>The control is appropriate for LDAP search and compare operations [RFC4511] and inappropriate for all other operations.</p>
<p>Its criticality must be TRUE; it has no value.</p>
<p>There is no corresponding response control.</p> <h2>CONSTRUCTOR ARGUMENTS</h2>
<p>Since the &quot;DontUseCopy&quot; control does not have any values, only the constructor arguments described in Net::LDAP::Control are supported</p> <h2>METHODS</h2>
<p>As there are no additional values in the control, only the methods in Net::LDAP::Control are available for &quot;Net::LDAP::Control::DontUseCopy&quot; objects.</p> <h2>SEE ALSO</h2>
<p>Net::LDAP, Net::LDAP::Control,</p> <h2>AUTHOR</h2>
<p>Peter Marschall &lt;peter@adpm.de&gt;.</p>
<p>Please report any bugs, or post any suggestions, to the perl-ldap mailing list &lt;perl-ldap@perl.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2014 Peter Marschall. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
