---
title: "Net::LDAP::Control::NoOp(3)"
name: "net-ldap-control-noop"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-ldap-control-noop/"
description: "Net::LDAP::Control::NoOp – LDAPv3 Tree Delete control object"
---

<p>Net::LDAP::Control::NoOp – LDAPv3 Tree Delete control object</p> <h2>SYNOPSIS</h2>
<pre><code> use Net::LDAP;
 use Net::LDAP::Control::NoOp;
 $ldap = Net::LDAP-&gt;new( "ldap.mydomain.eg" );
 $noop = Net::LDAP::Control::NoOp-&gt;new();
 $msg = $ldap-&gt;modify( 'cn=Barbara Jensen, o=University of Michigan, c=US',
                       control  =&gt; [ $noop ] );
 die "error: ",$msg-&gt;code(),": ",$msg-&gt;error()  if ($msg-&gt;code());</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Net::LDAP::Control::NoOp&quot; provides an interface for the creation and manipulation of objects that represent the &quot;No-Op&quot; control as described by draft-zeilenga-ldap-noop-01.txt &lt;https://tools.ietf.org/html/draft-zeilenga-ldap-noop-01&gt;.</p>
<p>The control, which has no corresponding response control, is appropriate for all LDAP update requests, including add, delete, modify, and moddn.</p>
<p>Its criticality is always &quot;TRUE&quot;; it has no value.</p>
<p>The presence of the &quot;No-Op&quot; control in an operation request message disables the normal effect of the operation; i.e. the server will do all processing necessary to perform the operation but not actually update the directory.</p> <h2>CONSTRUCTOR ARGUMENTS</h2>
<p>Since the &quot;NoOp&quot; control does not have any values, only the constructor arguments described in Net::LDAP::Control are supported</p> <h2>METHODS</h2>
<p>As there are no additional values in the control, only the methods in Net::LDAP::Control are available for &quot;Net::LDAP::Control::NoOp&quot; objects.</p> <h2>SEE ALSO</h2>
<p>Net::LDAP, Net::LDAP::Control,</p> <h2>AUTHOR</h2>
<p>Peter Marschall &lt;peter@adpm.de&gt;.</p>
<p>Please report any bugs, or post any suggestions, to the perl-ldap mailing list &lt;perl-ldap@perl.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2021 Peter Marschall. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
