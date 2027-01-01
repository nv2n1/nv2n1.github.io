---
title: "Net::LDAP::Intermediate::SyncInfo(3)"
name: "net-ldap-intermediate-syncinfo"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-ldap-intermediate-syncinfo/"
description: "Net::LDAP::Intermediate::SyncInfo – LDAPv3 Sync Info Message object"
---

<p>Net::LDAP::Intermediate::SyncInfo – LDAPv3 Sync Info Message object</p> <h2>SYNOPSIS</h2>
<pre><code>See Net::LDAP::Control::SyncRequest</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Net::LDAP::Intermediate::SyncInfo&quot; provides an interface for the creation and manipulation of objects that represent the &quot;Sync Info Message&quot; as described by RFC 4533.</p> <h2>CONSTRUCTOR ARGUMENTS</h2>
<p>In addition to the constructor arguments described in Net::LDAP::Intermediate the following are provided.</p>
<dl> 
<dt>TODO</dt> 

</dl> <h2>METHODS</h2>
<p>As with Net::LDAP::Intermediate each constructor argument described above is also available as a method on the object which will return the current value for the attribute if called without an argument, and set a new value for the attribute if called with an argument.</p> <h2>SEE ALSO</h2>
<p>Net::LDAP, Net::LDAP::Intermediate, Net::LDAP::Control, Net::LDAP::Control::SyncRequest, Net::LDAP::Control::SyncState, http://www.ietf.org/rfc/rfc4533.txt</p> <h2>AUTHOR</h2>
<p>Mathieu Parent &lt;math.parent@gmail.com&gt;</p>
<p>Please report any bugs, or post any suggestions, to the perl-ldap mailing list &lt;perl-ldap@perl.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2008 Mathieu Parent. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
