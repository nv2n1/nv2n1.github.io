---
title: "Net::LDAP::Control::Relax(3)"
name: "net-ldap-control-relax"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-ldap-control-relax/"
description: "Net::LDAP::Control::Relax – LDAPv3 Relax control object"
---

<p>Net::LDAP::Control::Relax – LDAPv3 Relax control object</p> <h2>SYNOPSIS</h2>
<pre><code> use Net::LDAP;
 use Net::LDAP::Control::Relax;
 $ldap = Net::LDAP-&gt;new( "ldap.mydomain.eg" );
 $relax = Net::LDAP::Control::Relax-&gt;new();
 $msg = $ldap-&gt;modify( 'dc=sub,dc=mydomain,dc=eg",
                       changes =&gt; [
                         replace =&gt; { modifyTimestamp =&gt; '19700101000000Z' } ],
                       control  =&gt; [ $relax ] );
 die "error: ",$msg-&gt;code(),": ",$msg-&gt;error()  if ($msg-&gt;code());</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Net::LDAP::Control::Relax&quot; provides an interface for the creation and manipulation of objects that represent the &quot;Relax&quot; control as described by draft-zeilenga-ldap-relax-03.txt</p>
<p>The control, which has no corresponding response control, is appropriate for all LDAP update requests, including add, delete, modify, and moddn.</p>
<p>The presence of the Relax control in an LDAP update request indicates the server temporarily relax X.500 model constraints during performance of the directory update.</p>
<p>It does not have a value and its criticality is always set to &quot;TRUE&quot;.</p> <h2>CONSTRUCTOR ARGUMENTS</h2>
<p>Since the &quot;Relax&quot; control does not have any values, only the constructor arguments described in Net::LDAP::Control are supported.</p> <h2>METHODS</h2>
<p>As there are no additional values in the control, only the methods in Net::LDAP::Control are available for &quot;Net::LDAP::Control::Relax&quot; objects.</p> <h2>SEE ALSO</h2>
<p>Net::LDAP, Net::LDAP::Control,</p> <h2>AUTHOR</h2>
<p>Peter Marschall &lt;peter@adpm.de&gt;.</p>
<p>Please report any bugs, or post any suggestions, to the perl-ldap mailing list &lt;perl-ldap@perl.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2013 Peter Marschall. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
