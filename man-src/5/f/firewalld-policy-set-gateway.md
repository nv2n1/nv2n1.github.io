---
title: "firewalld.policy-set-gateway(5)"
name: "firewalld-policy-set-gateway"
section: "5"
letter: "f"
url: "/docs/linux/man/5-firewalld-policy-set-gateway/"
description: "firewalld.policy-set-gateway – Firewalld Policy Set Gateway"
---

<p>firewalld.policy-set-gateway – Firewalld Policy Set Gateway</p> <h2>DESCRIPTION</h2> <h3>Policy Set: Gateway</h3>
<p>The Gateway policy set is a useful starting point for a home router. It enables masquerading, conntrack helpers, and forwarding between zones.</p>
<p>Zones used by this set are logically grouped. These groups name are used by the predefined policies.</p>
 <pre>            +-----------+                  +-----------+
            |    LAN    |                  |   WORLD   |
            |-----------|                  |-----------|
            | zones:    |                  | zones:    |
            |  internal |                  |  external |
            |  home     |                  |  public   |
            |  trusted  |                  |           |
            +-----------+                  +-----------+
                  |                              |
                  |                              |
                  |         +-----------+        |
                  +---------|   HOST    |--------+
                            |-----------|
                            | zones:    |
                  +---------|  HOST     |--------+
                  |         +-----------+        |
                  |                              |
                  |                              |
            +-----------+                  +-----------+
            |   WORK    |                  |    DMZ    |
            |-----------|                  |-----------|
            | zones:    |                  | zones:    |
            |  work     |                  |  dmz      |
            +-----------+                  +-----------+
            </pre> <h3>Policies in the Gateway set</h3>
<p>gateway-dmz-to-HOST</p>
<p>Enables services commonly needed for a gateway, e.g. dns, dhcp.</p><p>File location: <i>/usr/lib/firewalld/policies/gateway-dmz-to-HOST.xml</i></p> <p>gateway-lan-to-work</p>
<p>Allows all traffic from LAN to work. Enables masquerading and common connection tracking helpers.</p><p>File location: <i>/usr/lib/firewalld/policies/gateway-lan-to-work.xml</i></p> <p>gateway-lan-to-world</p>
<p>Allows all traffic from LAN to world. If an interface is added to the &quot;external&quot; zone then the traffic will be masqueraded. Also enables connection tracking helpers for common services, e.g. ftp.</p><p>File location: <i>/usr/lib/firewalld/policies/gateway-lan-to-world.xml</i></p> <p>gateway-lan-to-HOST</p>
<p>Enables services commonly needed for a gateway, e.g. dns, dhcp.</p><p>File location: <i>/usr/lib/firewalld/policies/gateway-lan-to-HOST.xml</i></p> <p>gateway-world-to-HOST</p>
<p>May be used to expose internal/dmz services to the world by adding a forward port to this policy.</p><p>Here is an example for adding a forward port. It forward port 8080 to 10.1.1.42:80.</p>
 <pre># firewall-cmd --permanent --policy gateway-world-to-HOST \
               --add-forward-port=port=8080:proto=tcp:toport=80:toaddr=10.1.1.42
# firewall-cmd --reload
                        </pre> <p>File location: <i>/usr/lib/firewalld/policies/gateway-world-to-HOST.xml</i></p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-firewall-applet/">firewall-applet</a></b>(1), <b><a href="/docs/linux/man/1-firewalld/">firewalld</a></b>(1), <b><a href="/docs/linux/man/1-firewall-cmd/">firewall-cmd</a></b>(1), <b><a href="/docs/linux/man/1-firewall-config/">firewall-config</a></b>(1), <b><a href="/docs/linux/man/5-firewalld-conf/">firewalld.conf</a></b>(5), <b><a href="/docs/linux/man/5-firewalld-direct/">firewalld.direct</a></b>(5), <b><a href="/docs/linux/man/5-firewalld-dbus/">firewalld.dbus</a></b>(5), <b><a href="/docs/linux/man/5-firewalld-icmptype/">firewalld.icmptype</a></b>(5), <b><a href="/docs/linux/man/1-firewall-offline-cmd/">firewall-offline-cmd</a></b>(1), <b><a href="/docs/linux/man/5-firewalld-richlanguage/">firewalld.richlanguage</a></b>(5), <b><a href="/docs/linux/man/5-firewalld-service/">firewalld.service</a></b>(5), <b><a href="/docs/linux/man/5-firewalld-zone/">firewalld.zone</a></b>(5), <b><a href="/docs/linux/man/5-firewalld-zones/">firewalld.zones</a></b>(5), <b>firewalld.policy</b>(5), <b>firewalld.policies</b>(5), <b><a href="/docs/linux/man/5-firewalld-ipset/">firewalld.ipset</a></b>(5), <b><a href="/docs/linux/man/5-firewalld-helper/">firewalld.helper</a></b>(5)</p> <h2>NOTES</h2>
<p>firewalld home page:</p>
<p><b>http://firewalld.org</b></p> <h2>AUTHORS</h2>
<p><b>Thomas Woerner</b> &lt;twoerner@redhat.com&gt;</p>
<p>Developer</p>
<p><b>Jiri Popelka</b> &lt;jpopelka@redhat.com&gt;</p>
<p>Developer</p>
<p><b>Eric Garver</b> &lt;eric@garver.life&gt;</p>
<p>Developer</p>
