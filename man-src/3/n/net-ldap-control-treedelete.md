---
title: "Net::LDAP::Control::TreeDelete(3)"
name: "net-ldap-control-treedelete"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-ldap-control-treedelete/"
description: "Net::LDAP::Control::TreeDelete – LDAPv3 Tree Delete control object"
---

<p>Net::LDAP::Control::TreeDelete – LDAPv3 Tree Delete control object</p> <h2>SYNOPSIS</h2>
<pre><code> use Net::LDAP;
 use Net::LDAP::Control::TreeDelete;
 $ldap = Net::LDAP-&gt;new( "ldap.mydomain.eg" );
 $treedel = Net::LDAP::Control::TreeDelete-&gt;new( critical =&gt; 1 );
 $msg = $ldap-&gt;delete( 'o=University of Michigan,c=US',
                       control  =&gt; [ $treedel ] );
 die "error: ",$msg-&gt;code(),": ",$msg-&gt;error()  if ($msg-&gt;code());</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Net::LDAP::Control::TreeDelete&quot; provides an interface for the creation and manipulation of objects that represent the &quot;TreeDelete&quot; control as described by draft-armijo-ldap-treedelete-02.txt &lt;https://tools.ietf.org/html/draft-armijo-ldap-treedelete-02&gt;</p>
<p>It allows the client to delete an entire subtree.</p>
<p>The control is appropriate for LDAP delete operations [RFC4511] only, and inappropriate for all other operations.</p>
<p>Its criticality may be TRUE or FALSE; it has no value.</p>
<p>There is no corresponding response control.</p> <h2>CONSTRUCTOR ARGUMENTS</h2>
<p>Since the &quot;TreeDelete&quot; control does not have any values, only the constructor arguments described in Net::LDAP::Control are supported</p> <h2>METHODS</h2>
<p>As there are no additional values in the control, only the methods in Net::LDAP::Control are available for &quot;Net::LDAP::Control::TreeDelete&quot; objects.</p> <h2>SEE ALSO</h2>
<p>Net::LDAP, Net::LDAP::Control,</p> <h2>AUTHOR</h2>
<p>Peter Marschall &lt;peter@adpm.de&gt;.</p>
<p>Please report any bugs, or post any suggestions, to the perl-ldap mailing list &lt;perl-ldap@perl.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2020 Peter Marschall. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
