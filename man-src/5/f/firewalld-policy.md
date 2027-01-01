---
title: "firewalld.policy(5)"
name: "firewalld-policy"
section: "5"
letter: "f"
url: "/docs/linux/man/5-firewalld-policy/"
description: "firewalld.policy – firewalld policy configuration files"
---

<p>firewalld.policy – firewalld policy configuration files</p> <h2>SYNOPSIS</h2>
<p>/etc/firewalld/policies/policy.xml</p><p>/usr/lib/firewalld/policies/policy.xml</p><h2>DESCRIPTION</h2>
<p>A firewalld policy configuration file contains the information for a policy. These are the policy descriptions, services, ports, protocols, icmp-blocks, masquerade, forward-ports and rich language rules in an XML file format. The file name has to be <i>policy_name</i>.xml where length of <i>policy_name</i> is currently limited to 17 chars.</p>
<p>This is the structure of a policy configuration file:</p>
 <pre>&lt;?xml version=&quot;1.0&quot; encoding=&quot;utf-8&quot;?&gt;
&lt;policy [version=&quot;<i>versionstring</i>&quot;] [target=&quot;<i>CONTINUE</i>|<i>ACCEPT</i>|<i>REJECT</i>|<i>DROP</i>&quot;] [priority=&quot;<i>priority</i>&quot;]&gt;
    [ &lt;disable/&gt; ]
    [ &lt;ingress-zone name=&quot;<i>zone</i>&quot;/&gt; ]
    [ &lt;egress-zone name=&quot;<i>zone</i>&quot;/&gt; ]
    
    [ &lt;short&gt;<i>short description</i>&lt;/short&gt; ]
    [ &lt;description&gt;<i>description</i>&lt;/description&gt; ]
    [ &lt;service name=&quot;<i>string</i>&quot;/&gt; ]
    [ &lt;port port=&quot;<i>portid</i>[-<i>portid</i>]&quot; protocol=&quot;<i>tcp</i>|<i>udp</i>|<i>sctp</i>|<i>dccp</i>&quot;/&gt; ]
    [ &lt;protocol value=&quot;<i>protocol</i>&quot;/&gt; ]
    [ &lt;icmp-block name=&quot;<i>string</i>&quot;/&gt; ]
    [ &lt;masquerade/&gt; ]
    [ &lt;forward-port port=&quot;<i>portid</i>[-<i>portid</i>]&quot; protocol=&quot;<i>tcp</i>|<i>udp</i>|<i>sctp</i>|<i>dccp</i>&quot; [to-port=&quot;<i>portid</i>[-<i>portid</i>]&quot;] [to-addr=&quot;<i>IP address</i>&quot;]/&gt; ]
    [ &lt;source-port port=&quot;<i>portid</i>[-<i>portid</i>]&quot; protocol=&quot;<i>tcp</i>|<i>udp</i>|<i>sctp</i>|<i>dccp</i>&quot;/&gt; ]
    [
        &lt;rule [family=&quot;<i>ipv4</i>|<i>ipv6</i>&quot;] [priority=&quot;<i>priority</i>&quot;]&gt;
            [ &lt;source address=&quot;<i>address</i>[/<i>mask</i>]&quot;|mac=&quot;<i>MAC</i>&quot;|ipset=&quot;<i>ipset</i>&quot; [invert=&quot;<i>True</i>&quot;]/&gt; ]
            [ &lt;destination address=&quot;<i>address</i>[/<i>mask</i>]&quot;|ipset=&quot;<i>ipset</i>&quot; [invert=&quot;<i>True</i>&quot;]/&gt; ]
            [
                &lt;service name=&quot;<i>string</i>&quot;/&gt; |
                &lt;port port=&quot;<i>portid</i>[-<i>portid</i>]&quot; protocol=&quot;<i>tcp</i>|<i>udp</i>|<i>sctp</i>|<i>dccp</i>&quot;/&gt; |
                &lt;protocol value=&quot;<i>protocol</i>&quot;/&gt; |
                &lt;icmp-block name=&quot;<i>icmptype</i>&quot;/&gt; |
                &lt;icmp-type name=&quot;<i>icmptype</i>&quot;/&gt; |
                &lt;masquerade/&gt; |
                &lt;forward-port port=&quot;<i>portid</i>[-<i>portid</i>]&quot; protocol=&quot;<i>tcp</i>|<i>udp</i>|<i>sctp</i>|<i>dccp</i>&quot; [to-port=&quot;<i>portid</i>[-<i>portid</i>]&quot;] [to-addr=&quot;<i>address</i>&quot;]/&gt;
            ]
            [
                &lt;log [prefix=&quot;<i>prefix text</i>&quot;] [level=&quot;<i>emerg</i>|<i>alert</i>|<i>crit</i>|<i>err</i>|<i>warn</i>|<i>notice</i>|<i>info</i>|<i>debug</i>&quot;]&gt; [&lt;limit value=&quot;<i>rate</i>/<i>duration</i>&quot;/&gt;] &lt;/log&gt; |
                &lt;nflog [group=&quot;<i>group id</i>&quot;] [prefix=&quot;<i>prefix text</i>&quot;] [queue-size=&quot;<i>threshold</i>&quot;]&gt; [&lt;limit value=&quot;<i>rate</i>/<i>duration</i>&quot;/&gt;] &lt;/nflog&gt;
            ]
            [ &lt;audit&gt; [&lt;limit value=&quot;<i>rate</i>/<i>duration</i>&quot;/&gt;] &lt;/audit&gt; ]
            [
                &lt;accept&gt; [&lt;limit value=&quot;<i>rate</i>/<i>duration</i>&quot;/&gt;] &lt;/accept&gt; |
                &lt;reject [type=&quot;<i>rejecttype</i>&quot;]&gt; [&lt;limit value=&quot;<i>rate</i>/<i>duration</i>&quot;/&gt;] &lt;/reject&gt; |
                &lt;drop&gt; [&lt;limit value=&quot;<i>rate</i>/<i>duration</i>&quot;/&gt;] &lt;/drop&gt; |
                &lt;mark set=&quot;<i>mark</i>[/<i>mask</i>]&quot;&gt; [&lt;limit value=&quot;<i>rate</i>/<i>duration</i>&quot;/&gt;] &lt;/mark&gt;
            ]
        &lt;/rule&gt;
    ]
&lt;/policy&gt;
            </pre> <p>The config can contain these tags and attributes. Some of them are mandatory, others optional.</p> <h3>policy</h3>
<p>The mandatory policy start and end tag defines the policy. This tag can only be used once in a policy configuration file. There are optional attributes for policy:</p>
<p>version=&quot;<i>string</i>&quot;</p>
<p>To give the policy a version.</p>
<p>target=&quot;<i>CONTINUE</i>|<i>ACCEPT</i>|<i>REJECT</i>|<i>DROP</i>&quot;</p>
<p>Can be used to accept, reject or drop every packet that doesn't match any rule (port, service, etc.). The <i>CONTINUE</i> is the default and used for policies that are non-terminal.</p> <h3>disable</h3>
<p>Is an optional empty-element tag. It can be used only once. If it's present the policy is disabled and will not activate.</p> <h3>ingress-zone</h3>
<p>An optional element that can be used several times. It can be the name of a firewalld zone or one of the symbolic zones: HOST, ANY. See <b>firewalld.policies</b>(5) for information about symbolic zones.</p> <h3>egress-zone</h3>
<p>An optional element that can be used several times. It can be the name of a firewalld zone or one of the symbolic zones: HOST, ANY. See <b>firewalld.policies</b>(5) for information about symbolic zones.</p> <h3>short</h3>
<p>Is an optional start and end tag and is used to give a more readable name.</p> <h3>description</h3>
<p>Is an optional start and end tag to have a description.</p> <h3>service</h3>
<p>Is an optional empty-element tag and can be used several times to have more than one service entry enabled. A service entry has exactly one attribute:</p>
<p>name=&quot;<i>string</i>&quot;</p>
<p>The name of the service to be enabled. To get a list of valid service names <b>firewall-cmd --get-services</b> can be used.</p> <h3>port</h3>
<p>Is an optional empty-element tag and can be used several times to have more than one port entry. All attributes of a port entry are mandatory:</p>
<p>port=&quot;<i>portid</i>[-<i>portid</i>]&quot;</p>
<p>The port can either be a single port number <i>portid</i> or a port range <i>portid</i>-<i>portid</i>.</p>
<p>protocol=&quot;<i>tcp</i>|<i>udp</i>|<i>sctp</i>|<i>dccp</i>&quot;</p>
<p>The protocol can either be <i>tcp</i>, <i>udp</i>, <i>sctp</i> or <i>dccp</i>.</p> <h3>protocol</h3>
<p>Is an optional empty-element tag and can be used several times to have more than one protocol entry. All protocol has exactly one attribute:</p>
<p>value=&quot;<i>string</i>&quot;</p>
<p>The protocol can be any protocol supported by the system. Please have a look at <i>/etc/protocols</i> for supported protocols.</p> <h3>icmp-block</h3>
<p>Is an optional empty-element tag and can be used several times to have more than one icmp-block entry. Each icmp-block tag has exactly one mandatory attribute:</p>
<p>name=&quot;<i>string</i>&quot;</p>
<p>The name of the Internet Control Message Protocol (ICMP) type to be blocked. To get a list of valid ICMP types <b>firewall-cmd --get-icmptypes</b> can be used.</p> <h3>masquerade</h3>
<p>Is an optional empty-element tag. It can be used only once. If it's present masquerading is enabled.</p> <h3>forward-port</h3>
<p>Is an optional empty-element tag and can be used several times to have more than one port or packet forward entry. There are mandatory and also optional attributes for forward ports:</p>
<p><b>Mandatory attributes:</b> <br/>
</p> <p>The local port and protocol to be forwarded.</p>
<p>port=&quot;<i>portid</i>[-<i>portid</i>]&quot;</p>
<p>The port can either be a single port number <i>portid</i> or a port range <i>portid</i>-<i>portid</i>.</p>
<p>protocol=&quot;<i>tcp</i>|<i>udp</i>|<i>sctp</i>|<i>dccp</i>&quot;</p>
<p>The protocol can either be <i>tcp</i>, <i>udp</i>, <i>sctp</i> or <i>dccp</i>.</p> <p><b>Optional attributes:</b> <br/>
</p> <p>The destination of the forward. For local forwarding add <b>to-port</b> only. For remote forwarding add <b>to-addr</b> and use <b>to-port</b> optionally if the destination port on the destination machine should be different.</p>
<p>to-port=&quot;<i>portid</i>[-<i>portid</i>]&quot;</p>
<p>The destination port or port range to forward to. If omitted, the value of the port= attribute will be used altogether with the to-addr attribute.</p>
<p>to-addr=&quot;<i>address</i>&quot;</p>
<p>The destination IP address either for IPv4 or IPv6.</p> <p><b>Special Note:</b> <br/>
</p> <p>When used with a <b>policy</b>, it's impossible for the firewall backend to determine the egress zone. See section <i>UNKNOWN DESTINATIONS</i> in <b><a href="/docs/linux/man/1-firewall-cmd/">firewall-cmd</a></b>(1) for more information.</p> <h3>source-port</h3>
<p>Is an optional empty-element tag and can be used several times to have more than one source port entry. All attributes of a source port entry are mandatory:</p>
<p>port=&quot;<i>portid</i>[-<i>portid</i>]&quot;</p>
<p>The port can either be a single port number <i>portid</i> or a port range <i>portid</i>-<i>portid</i>.</p>
<p>protocol=&quot;<i>tcp</i>|<i>udp</i>|<i>sctp</i>|<i>dccp</i>&quot;</p>
<p>The protocol can either be <i>tcp</i>, <i>udp</i>, <i>sctp</i> or <i>dccp</i>.</p> <h3>rule</h3>
<p>Is an optional element tag and can be used several times to have more than one rich language rule entry.</p>
<p>The general rule structure:</p>
 <pre>&lt;rule [family=&quot;<i>ipv4</i>|<i>ipv6</i>&quot;] [priority=&quot;<i>priority</i>&quot;]&gt;
    [ &lt;source address=&quot;<i>address</i>[/<i>mask</i>]&quot;|mac=&quot;<i>MAC</i>&quot;|ipset=&quot;<i>ipset</i>&quot; [invert=&quot;<i>True</i>&quot;]/&gt; ]
    [ &lt;destination address=&quot;<i>address</i>[/<i>mask</i>]&quot;|ipset=&quot;<i>ipset</i>&quot; [invert=&quot;<i>True</i>&quot;]/&gt; ]
    [
        &lt;service name=&quot;<i>string</i>&quot;/&gt; |
        &lt;port port=&quot;<i>portid</i>[-<i>portid</i>]&quot; protocol=&quot;<i>tcp</i>|<i>udp</i>|<i>sctp</i>|<i>dccp</i>&quot;/&gt; |
        &lt;protocol value=&quot;<i>protocol</i>&quot;/&gt; |
        &lt;icmp-block name=&quot;<i>icmptype</i>&quot;/&gt; |
        &lt;icmp-type name=&quot;<i>icmptype</i>&quot;/&gt; |
        &lt;masquerade/&gt; |
        &lt;forward-port port=&quot;<i>portid</i>[-<i>portid</i>]&quot; protocol=&quot;<i>tcp</i>|<i>udp</i>|<i>sctp</i>|<i>dccp</i>&quot; [to-port=&quot;<i>portid</i>[-<i>portid</i>]&quot;] [to-addr=&quot;<i>address</i>&quot;]/&gt; |
        &lt;source-port port=&quot;<i>portid</i>[-<i>portid</i>]&quot; protocol=&quot;<i>tcp</i>|<i>udp</i>|<i>sctp</i>|<i>dccp</i>&quot;/&gt; |
    ]
    [
        &lt;log [prefix=&quot;<i>prefix text</i>&quot;] [level=&quot;<i>emerg</i>|<i>alert</i>|<i>crit</i>|<i>err</i>|<i>warn</i>|<i>notice</i>|<i>info</i>|<i>debug</i>&quot;]&gt; [&lt;limit value=&quot;<i>rate</i>/<i>duration</i>&quot;/&gt;] &lt;/log&gt; |
        &lt;nflog [group=&quot;<i>group id</i>&quot;] [prefix=&quot;<i>prefix text</i>&quot;] [queue-size=&quot;<i>threshold</i>&quot;]&gt; [&lt;limit value=&quot;<i>rate</i>/<i>duration</i>&quot;/&gt;] &lt;/nflog&gt;
    ]
    [ &lt;audit&gt; [&lt;limit value=&quot;<i>rate</i>/<i>duration</i>&quot;/&gt;] &lt;/audit&gt; ]
    [
        &lt;accept&gt; [&lt;limit value=&quot;<i>rate</i>/<i>duration</i>&quot;/&gt;] &lt;/accept&gt; |
        &lt;reject [type=&quot;<i>rejecttype</i>&quot;]&gt; [&lt;limit value=&quot;<i>rate</i>/<i>duration</i>&quot;/&gt;] &lt;/reject&gt; |
        &lt;drop&gt; [&lt;limit value=&quot;<i>rate</i>/<i>duration</i>&quot;/&gt;] &lt;/drop&gt; |
        &lt;mark set=&quot;<i>mark</i>[/<i>mask</i>]&quot;&gt; [&lt;limit value=&quot;<i>rate</i>/<i>duration</i>&quot;/&gt;] &lt;/mark&gt;
    ]
&lt;/rule&gt;
        </pre> <p>Rule structure for source black or white listing:</p>
 <pre>&lt;rule [family=&quot;<i>ipv4</i>|<i>ipv6</i>&quot;] [priority=&quot;<i>priority</i>&quot;]&gt;
    &lt;source address=&quot;<i>address</i>[/<i>mask</i>]&quot;|mac=&quot;<i>MAC</i>&quot;|ipset=&quot;<i>ipset</i>&quot; [invert=&quot;<i>True</i>&quot;]/&gt;
    [
        &lt;log [prefix=&quot;<i>prefix text</i>&quot;] [level=&quot;<i>emerg</i>|<i>alert</i>|<i>crit</i>|<i>err</i>|<i>warn</i>|<i>notice</i>|<i>info</i>|<i>debug</i>&quot;]&gt; [&lt;limit value=&quot;<i>rate</i>/<i>duration</i>&quot;/&gt;] &lt;/log&gt; |
        &lt;nflog [group=&quot;<i>group id</i>&quot;] [prefix=&quot;<i>prefix text</i>&quot;] [queue-size=&quot;<i>threshold</i>&quot;]&gt; [&lt;limit value=&quot;<i>rate</i>/<i>duration</i>&quot;/&gt;] &lt;/nflog&gt;
    ]
    [ &lt;audit&gt; [&lt;limit value=&quot;<i>rate</i>/<i>duration</i>&quot;/&gt;] &lt;/audit&gt; ]
    &lt;accept&gt; [&lt;limit value=&quot;<i>rate</i>/<i>duration</i>&quot;/&gt;] &lt;/accept&gt; |
    &lt;reject [type=&quot;<i>rejecttype</i>&quot;]&gt; [&lt;limit value=&quot;<i>rate</i>/<i>duration</i>&quot;/&gt;] &lt;/reject&gt; |
    &lt;drop&gt; [&lt;limit value=&quot;<i>rate</i>/<i>duration</i>&quot;/&gt;] &lt;/drop&gt;
&lt;/rule&gt;
        </pre> <p>For a full description on rich language rules, please have a look at <b><a href="/docs/linux/man/5-firewalld-richlanguage/">firewalld.richlanguage</a></b>(5).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-firewall-applet/">firewall-applet</a></b>(1), <b><a href="/docs/linux/man/1-firewalld/">firewalld</a></b>(1), <b><a href="/docs/linux/man/1-firewall-cmd/">firewall-cmd</a></b>(1), <b><a href="/docs/linux/man/1-firewall-config/">firewall-config</a></b>(1), <b><a href="/docs/linux/man/5-firewalld-conf/">firewalld.conf</a></b>(5), <b><a href="/docs/linux/man/5-firewalld-direct/">firewalld.direct</a></b>(5), <b><a href="/docs/linux/man/5-firewalld-dbus/">firewalld.dbus</a></b>(5), <b><a href="/docs/linux/man/5-firewalld-icmptype/">firewalld.icmptype</a></b>(5), <b><a href="/docs/linux/man/1-firewall-offline-cmd/">firewall-offline-cmd</a></b>(1), <b><a href="/docs/linux/man/5-firewalld-richlanguage/">firewalld.richlanguage</a></b>(5), <b><a href="/docs/linux/man/5-firewalld-service/">firewalld.service</a></b>(5), <b><a href="/docs/linux/man/5-firewalld-zone/">firewalld.zone</a></b>(5), <b><a href="/docs/linux/man/5-firewalld-zones/">firewalld.zones</a></b>(5), <b>firewalld.policy</b>(5), <b>firewalld.policies</b>(5), <b><a href="/docs/linux/man/5-firewalld-ipset/">firewalld.ipset</a></b>(5), <b><a href="/docs/linux/man/5-firewalld-helper/">firewalld.helper</a></b>(5)</p> <h2>NOTES</h2>
<p>firewalld home page:</p>
<p><b>http://firewalld.org</b></p> <h2>AUTHORS</h2>
<p><b>Thomas Woerner</b> &lt;twoerner@redhat.com&gt;</p>
<p>Developer</p>
<p><b>Jiri Popelka</b> &lt;jpopelka@redhat.com&gt;</p>
<p>Developer</p>
<p><b>Eric Garver</b> &lt;eric@garver.life&gt;</p>
<p>Developer</p>
