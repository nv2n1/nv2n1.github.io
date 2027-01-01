---
title: "Net::LDAP::Extra(3)"
name: "net-ldap-extra"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-ldap-extra/"
description: "Net::LDAP::Extra – Load extra Net::LDAP methods"
---

<p>Net::LDAP::Extra -- Load extra Net::LDAP methods</p> <h2>SYNOPSIS</h2>
<pre><code>  use Net::LDAP::Extra qw(my_extn);
  $ldap = Net::LDAP-&gt;new( ... );
  $ldap-&gt;my_extn( ... );</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Net::LDAP::Extra&quot; allows extra methods to be added to Net::LDAP. Normally such methods would be added by sub-classing Net::LDAP, but this proves to get messy as different people write different additions and others want to use multiple of these sub-classes. Users end up having to create sub-classes of their own which inherit from all the extension sub-classes just so they can get all the features.</p>
<p>&quot;Net::LDAP::Extra&quot; allows methods to be added directly to all Net::LDAP objects. This can be done by creating a class &quot;Net::LDAP::Extra::name&quot; which exports functions. A &quot;use Net::LDAP::Extra qw(name)&quot; will then make these functions available as a methods on all &quot;Net::LDAP&quot; objects.</p>
<p>Care should be taken when choosing names for the functions to export to ensure that they do not clash with others.</p> <h2>SEE ALSO</h2>
<p>Net::LDAP::Extra::AD,</p>
