---
title: "firewalld.policies(5)"
name: "firewalld-policies"
section: "5"
letter: "f"
url: "/docs/linux/man/5-firewalld-policies/"
description: "firewalld.policies – firewalld policies"
---

<p>firewalld.policies – firewalld policies</p> <h2>DESCRIPTION</h2> <h3>What is a policy?</h3>
<p>A policy applies a set of rules to traffic flowing between zones (see zones (see <b><a href="/docs/linux/man/5-firewalld-zones/">firewalld.zones</a></b>(5)). The policy affects traffic in a stateful unidirectional manner, e.g. zoneA to zoneB. This allows asymmetric filtering policies.</p>
<p>A policy's relationship to zones is defined by assigning a set of ingress zones and a set of egress zones. For example, if the set of ingress zones contains &quot;internal&quot; and the set of egress zones contains &quot;external&quot; then the policy will affect all traffic flowing from the &quot;internal&quot; zone to the &quot;external&quot; zone. However, since policies are unidirectional it will not apply to traffic flowing from &quot;external&quot; to &quot;internal&quot;. The ingress set and egress set may contain multiple zones.</p>
<p>Below as a visual representation of policy foobar followed by the CLI commands to create it. This policy would affect traffic flowing from the internal zone to the external zone. Initially, the target is set to ACCEPT to allow all traffic. This is common if the internal network is trusted.</p>
 <pre>                +----------+           +----------+
                |          |  policy   |          |
                | internal | --------&gt; | external |
                |   zone   |  foobar   |   zone   |
                |          |           |          |
                +----------+           +----------+
            </pre>  <pre>                # firewall-cmd --permanent --new-policy foobar
                # firewall-cmd --permanent --policy foobar --add-ingress-zone internal
                # firewall-cmd --permanent --policy foobar --add-egress-zone external
                # firewall-cmd --permanent --policy foobar --set-target ACCEPT
                # firewall-cmd --reload
            </pre> <p>Perhaps it makes sense to be more restrictive. This example changes foobar so that it only allows: dns, http, and https traffic. Everything else is blocked. Clients would only be allowed to surf the web.</p>
 <pre>                # firewall-cmd --permanent --policy foobar --set-target REJECT
                # firewall-cmd --permanent --policy foobar --add-service dns
                # firewall-cmd --permanent --policy foobar --add-service http
                # firewall-cmd --permanent --policy foobar --add-service https
                # firewall-cmd --reload
            </pre> <h3>Active Policies</h3>
<p>Policies only become active if all of the following are true.</p>

<p>•The policy is not disabled.</p>

<p>•The ingress zones list contain at least one regular zone or a single symbolic zone.</p>

<p>•The egress zones list contain at least one regular zone or a single symbolic zone.</p>

<p>•For non symbolic zones, the zone must be active. That is, it must have interfaces or sources assigned to it.</p>
<p>If the policy is not active then the policy has no effect.</p> <h3>Symbolic Zones</h3>
<p>Regular zones are not enough to express every form of packet filtering. For example there is no zone to represent traffic flowing to or from the host running firewalld. As such, there are some symbolic zones to fill these gaps. However, symbolic zones are unique in that they're the only zone allowed in the ingress or egress zone sets. For example, you cannot use &quot;public&quot; and &quot;HOST&quot; in the ingress zones.</p>
<p>Symbolic zones:</p>

<p>1.HOST</p><p>This symbolic zone is for traffic flowing to or from the host running firewalld. This corresponds to netfilter (iptables/nftables) chains INPUT and OUTPUT.</p>

<p>•If used in the egress zones list it will apply to traffic on the INPUT chain.</p>

<p>•If used in the ingress zones list it will apply to traffic on the OUTPUT chain.</p> 
<p>2.ANY</p><p>This symbolic zone behaves like a wildcard for the ingress and egress zones. With the exception that it does not include &quot;HOST&quot;. It's useful if you want a policy to apply to every zone.</p>

<p>•If used in the ingress zones list it will apply for traffic originating from any zone.</p>

<p>•If used in the egress zones list it will apply for traffic destined to any zone.</p> <h3>Predefined Policies</h3>
<p>firewalld ships with some predefined policies. These may or may not be active by default. For details see the description of each policy.</p>

<p>•allow-host-ipv6</p> <h3>Similarity to Zones</h3>
<p>Policies are similar to zones in that they are an attachment point for firewalld's primitives: services, ports, forward ports, etc. This is not a coincidence. Policies are a generalization of how zones have traditionally achieved filtering. In fact, in modern firewalld zones are internally implemented as a set of policies.</p>
<p>The main difference between policies and zones is that policies allow filtering in all directions: input, output, and forwarding. With a couple of exceptions zones only allow input filtering which is sufficient for an end station firewalling. However, for network level filtering or filtering on behalf of virtual machines and containers something more flexible, i.e. policies, are needed.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-firewall-applet/">firewall-applet</a></b>(1), <b><a href="/docs/linux/man/1-firewalld/">firewalld</a></b>(1), <b><a href="/docs/linux/man/1-firewall-cmd/">firewall-cmd</a></b>(1), <b><a href="/docs/linux/man/1-firewall-config/">firewall-config</a></b>(1), <b><a href="/docs/linux/man/5-firewalld-conf/">firewalld.conf</a></b>(5), <b><a href="/docs/linux/man/5-firewalld-direct/">firewalld.direct</a></b>(5), <b><a href="/docs/linux/man/5-firewalld-dbus/">firewalld.dbus</a></b>(5), <b><a href="/docs/linux/man/5-firewalld-icmptype/">firewalld.icmptype</a></b>(5), <b><a href="/docs/linux/man/1-firewall-offline-cmd/">firewall-offline-cmd</a></b>(1), <b><a href="/docs/linux/man/5-firewalld-richlanguage/">firewalld.richlanguage</a></b>(5), <b><a href="/docs/linux/man/5-firewalld-service/">firewalld.service</a></b>(5), <b><a href="/docs/linux/man/5-firewalld-zone/">firewalld.zone</a></b>(5), <b><a href="/docs/linux/man/5-firewalld-zones/">firewalld.zones</a></b>(5), <b>firewalld.policy</b>(5), <b>firewalld.policies</b>(5), <b><a href="/docs/linux/man/5-firewalld-ipset/">firewalld.ipset</a></b>(5), <b><a href="/docs/linux/man/5-firewalld-helper/">firewalld.helper</a></b>(5)</p> <h2>NOTES</h2>
<p>firewalld home page:</p>
<p><b>http://firewalld.org</b></p> <h2>AUTHORS</h2>
<p><b>Thomas Woerner</b> &lt;twoerner@redhat.com&gt;</p>
<p>Developer</p>
<p><b>Jiri Popelka</b> &lt;jpopelka@redhat.com&gt;</p>
<p>Developer</p>
<p><b>Eric Garver</b> &lt;eric@garver.life&gt;</p>
<p>Developer</p>
