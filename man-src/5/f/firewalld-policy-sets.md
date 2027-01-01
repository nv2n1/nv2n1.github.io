---
title: "firewalld.policy-sets(5)"
name: "firewalld-policy-sets"
section: "5"
letter: "f"
url: "/docs/linux/man/5-firewalld-policy-sets/"
description: "firewalld.policy-sets – Policy Sets"
---

<p>firewalld.policy-sets – Policy Sets</p> <h2>DESCRIPTION</h2> <h3>What Are Policy Sets?</h3>
<p>Policy sets are collections of policies that serve as starting configuration for specific use cases, e.g. a home router. They provide an easy way to get started. Users may then fine tune the configuration for their environment. Every policy set has a dedicated man page to explain its use case.</p>
<p>All policy sets shipped by firewalld are administratively disabled by default. Using them is a matter of adding your interfaces to zones and removing the disable.</p> <h3>Enabling a Policy Set</h3>
<p>Below is a complete example for using the gateway policy set. In this example: eth0 is the LAN interface, and eth1 is the uplink to the internet.</p>
 <pre>	      # firewall-cmd --permanent --zone internal eth0
	      # firewall-cmd --permanent --zone external eth1
	      # firewall-cmd --permanent --policy-set gateway --remove-disable
	      # firewall-cmd --reload
            </pre> <h3>Enabling Multiple Policy Sets</h3>
<p>Policy sets are guaranteed to interoperate. Multiple policy sets may be enabled simultaneously.</p> <h3>Existing Policy Sets</h3>
<p>gateway</p>
<p>Provides basic functionality for a gateway, e.g. a home router. See <b>firewalld.policy-set-gateway</b>(5).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-firewall-applet/">firewall-applet</a></b>(1), <b><a href="/docs/linux/man/1-firewalld/">firewalld</a></b>(1), <b><a href="/docs/linux/man/1-firewall-cmd/">firewall-cmd</a></b>(1), <b><a href="/docs/linux/man/1-firewall-config/">firewall-config</a></b>(1), <b><a href="/docs/linux/man/5-firewalld-conf/">firewalld.conf</a></b>(5), <b><a href="/docs/linux/man/5-firewalld-direct/">firewalld.direct</a></b>(5), <b><a href="/docs/linux/man/5-firewalld-dbus/">firewalld.dbus</a></b>(5), <b><a href="/docs/linux/man/5-firewalld-icmptype/">firewalld.icmptype</a></b>(5), <b><a href="/docs/linux/man/1-firewall-offline-cmd/">firewall-offline-cmd</a></b>(1), <b><a href="/docs/linux/man/5-firewalld-richlanguage/">firewalld.richlanguage</a></b>(5), <b><a href="/docs/linux/man/5-firewalld-service/">firewalld.service</a></b>(5), <b><a href="/docs/linux/man/5-firewalld-zone/">firewalld.zone</a></b>(5), <b><a href="/docs/linux/man/5-firewalld-zones/">firewalld.zones</a></b>(5), <b>firewalld.policy</b>(5), <b>firewalld.policies</b>(5), <b><a href="/docs/linux/man/5-firewalld-ipset/">firewalld.ipset</a></b>(5), <b><a href="/docs/linux/man/5-firewalld-helper/">firewalld.helper</a></b>(5)</p> <h2>NOTES</h2>
<p>firewalld home page:</p>
<p><b>http://firewalld.org</b></p> <h2>AUTHORS</h2>
<p><b>Thomas Woerner</b> &lt;twoerner@redhat.com&gt;</p>
<p>Developer</p>
<p><b>Jiri Popelka</b> &lt;jpopelka@redhat.com&gt;</p>
<p>Developer</p>
<p><b>Eric Garver</b> &lt;eric@garver.life&gt;</p>
<p>Developer</p>
