---
title: "shorewall6-tunnels(5)"
name: "shorewall6-tunnels"
section: "5"
letter: "s"
url: "/docs/linux/man/5-shorewall6-tunnels/"
description: "tunnels – Shorewall VPN definition file"
---

<p>tunnels – Shorewall VPN definition file</p> <h2>SYNOPSIS</h2>
<pre><code>/etc/shorewall[6]/tunnels</code></pre><h2>DESCRIPTION</h2>
<p>The tunnels file is used to define rules for encapsulated (usually encrypted) traffic to pass between the Shorewall system and a remote gateway. Traffic flowing through the tunnel is handled using the normal zone/policy/rule mechanism. See <b>https://shorewall.org/VPNBasics.html</b>[1] for details.</p>
<p>The columns in the file are as follows.</p>
<p><b>TYPE</b> - {<b>ipsec</b>[<b>:{noah</b>|ah}]|<b>ipsecnat</b>|<b>ipip</b>|<b>gre</b>|l2tp|<b>pptpclient</b>|<b>pptpserver</b>|?COMMENT|{<b>openvpn</b>|<b>openvpnclient</b>|<b>openvpnserver</b>}[:{<b>tcp</b>|<b>udp</b>}]<b>[</b>:<i>port</i>]|<b>generic</b><b>:</b><i>protocol</i>[<b>:</b><i>port</i>]}</p>
<p>Types are as follows:</p> <pre>        <b>6to4</b> or <b>6in4</b>  - 6to4 or 6in4 tunnel. The <b>6in4</b> synonym was added in 4.4.24.
        <b>ipsec</b>         - IPv4 IPSEC
        <b>ipsecnat</b>      - IPv4 IPSEC with NAT Traversal (UDP port 4500 encapsulation)
        <b>ipip</b>          - IPv4 encapsulated in IPv4 (Protocol 4)
        <b>gre</b>           - Generalized Routing Encapsulation (Protocol 47)
        <b>l2tp</b>          - Layer 2 Tunneling Protocol (UDP port 1701)
        <b>pptpclient</b>    - PPTP Client runs on the firewall
        <b>pptpserver</b>    - PPTP Server runs on the firewall
        <b>openvpn</b>       - OpenVPN in point-to-point mode
        <b>openvpnclient</b> - OpenVPN client runs on the firewall
        <b>openvpnserver</b> - OpenVPN server runs on the firewall
        <b>generic</b>       - Other tunnel type
        <b>tinc</b>          - TINC (added in Shorewall 4.6.6)</pre> <p>If the type is <b>ipsec</b>, it may be followed by <b>:ah</b> to indicate that the Authentication Headers protocol (51) is used by the tunnel (the default is <b>:noah</b> which means that protocol 51 is not used). NAT traversal is only supported with ESP (protocol 50) so <b>ipsecnat</b> tunnels don't allow the <b>ah</b> option (<b>ipsecnat:noah</b> may be specified but is redundant).</p>
<p>If type is <b>openvpn</b>, <b>openvpnclient</b> or <b>openvpnserver</b> it may optionally be followed by &quot;:&quot; and <b>tcp</b> or <b>udp</b> to specify the protocol to be used. If not specified, <b>udp</b> is assumed.</p>
<p>If type is <b>openvpn</b>, <b>openvpnclient</b> or <b>openvpnserver</b> it may optionally be followed by &quot;:&quot; and the port number used by the tunnel. if no &quot;:&quot; and port number are included, then the default port of 1194 will be used. . Where both the protocol and port are specified, the protocol must be given first (e.g., openvpn:tcp:4444).</p>
<p>If type is <b>generic</b>, it must be followed by &quot;:&quot; and a protocol name (from /etc/protocols) or a protocol number. If the protocol is <b>tcp</b> or <b>udp</b> (6 or 17), then it may optionally be followed by &quot;:&quot; and a port number.</p>
<p>Comments may be attached to Netfilter rules generated from entries in this file through the use of /COMMENT lines. These lines begin with ?COMMENT; the remainder of the line is treated as a comment which is attached to subsequent rules until another ?COMMENT line is found or until the end of the file is reached. To stop adding comments to rules, use a line containing only ?COMMENT.</p>

<p><br/>
<b>Note</b>
<br/>
Beginning with Shorewall 4.5.11, ?COMMENT is a synonym for COMMENT and is preferred.</p> <p><b>ZONE</b> - <i>zone</i></p>
<p>The <i>zone</i> of the physical interface through which tunnel traffic passes. This is normally your internet zone.</p>
<p><b>GATEWAY</b>(S) (gateway or gateways) - <i>address-or-range</i> <b>[ , ... ]</b></p>
<p>The IP address of the remote tunnel gateway. If the remote gateway has no fixed address (Road Warrior) then specify the gateway as <b>0.0.0.0/0</b>. May be specified as a network address and if your kernel and iptables include iprange match support then IP address ranges are also allowed.</p><p>Beginning with Shorewall 4.5.3, a list of addresses or ranges may be given. Exclusion (<b>shorewall-exclusion</b>[2] (5) ) is not supported.</p> <p><b>GATEWAY ZONES</b> (gateway_zone or gateway_zones) - [<i>zone</i>[<b>,</b><i>zone</i>]...]</p>
<p>Optional. If the gateway system specified in the third column is a standalone host then this column should contain a comma-separated list of the names of the zones that the host might be in. This column only applies to IPSEC tunnels where it enables ISAKMP traffic to flow through the tunnel to the remote gateway(s).</p> <h2>EXAMPLE</h2>
<p>IPv4 Example 1:</p>
<p>IPSec tunnel.</p><p>The remote gateway is 4.33.99.124 and the remote subnet is 192.168.9.0/24. The tunnel does not use the AH protocol</p>
 <pre>        #TYPE           ZONE    GATEWAY
        ipsec:noah      net     4.33.99.124</pre> <p>IPv4 Example 2:</p>
<p>Road Warrior (LapTop that may connect from anywhere) where the &quot;gw&quot; zone is used to represent the remote LapTop</p> <pre>        #TYPE           ZONE    GATEWAY         GATEWAY ZONES
        ipsec           net     0.0.0.0/0       gw</pre> <p>IPv4 Example 3:</p>
<p>Host 4.33.99.124 is a standalone system connected via an ipsec tunnel to the firewall system. The host is in zone gw.</p> <pre>        #TYPE           ZONE    GATEWAY         GATEWAY ZONES
        ipsec           net     4.33.99.124     gw</pre> <p>IPv4 Example 4:</p>
<p>Road Warriors that may belong to zones vpn1, vpn2 or vpn3. The FreeS/Wan _updown script will add the host to the appropriate zone using the <b>shorewall add</b> command on connect and will remove the host from the zone at disconnect time.</p> <pre>        #TYPE           ZONE    GATEWAY         GATEWAY ZONES
        ipsec           net     0.0.0.0/0       vpn1,vpn2,vpn3</pre> <p>IPv4 Example 5:</p>
<p>You run the Linux PPTP client on your firewall and connect to server 192.0.2.221.</p> <pre>        #TYPE           ZONE    GATEWAY         GATEWAY ZONES
        pptpclient      net     192.0.2.221</pre> <p>IPv4 Example 6:</p>
<p>You run a PPTP server on your firewall.</p> <pre>        #TYPE           ZONE    GATEWAY         GATEWAY ZONES
        pptpserver      net     0.0.0.0/0</pre> <p>Example 7:</p>
<p>OPENVPN tunnel. The remote gateway is 4.33.99.124 and openvpn uses port 7777.</p> <pre>        #TYPE           ZONE    GATEWAY         GATEWAY ZONES
        openvpn:7777    net     4.33.99.124</pre> <p>IPv4 Example 8:</p>
<p>You have a tunnel that is not one of the supported types. Your tunnel uses UDP port 4444. The other end of the tunnel is 4.3.99.124.</p> <pre>        #TYPE            ZONE    GATEWAY         GATEWAY ZONES
        generic:udp:4444 net     4.3.99.124</pre> <p>IPv4 Example 9:</p>
<p>TINC tunnel where the remote gateways are not specified. If you wish to specify a list of gateways, you can do so in the GATEWAY column.</p> <pre>        #TYPE            ZONE    GATEWAY          GATEWAY ZONES
        tinc             net     0.0.0.0/0</pre> <p>IPv6 Example 1:</p>
<p>IPSec tunnel.</p><p>The remote gateway is 2001:cec792b4:1::44. The tunnel does not use the AH protocol</p>
 <pre>        #TYPE           ZONE    GATEWAY
        ipsec:noah      net     2002:cec792b4:1::44</pre> <p>IPv6 Example 2:</p>
<p>Road Warrior (LapTop that may connect from anywhere) where the &quot;gw&quot; zone is used to represent the remote LapTop</p> <pre>        #TYPE           ZONE    GATEWAY                 GATEWAY ZONES
        ipsec           net     ::/0                    gw</pre> <p>IPv6 Example 3:</p>
<p>Host 2001:cec792b4:1::44 is a standalone system connected via an ipsec tunnel to the firewall system. The host is in zone gw.</p> <pre>        #TYPE           ZONE    GATEWAY                 GATEWAY ZONES
        ipsec           net     2001:cec792b4:1::44     gw</pre> <p>IPv6 Example 4:</p>
<p>OPENVPN tunnel. The remote gateway is 2001:cec792b4:1::44 and openvpn uses port 7777.</p> <pre>        #TYPE           ZONE    GATEWAY                 GATEWAY ZONES
        openvpn:7777    net     2001:cec792b4:1::44</pre> <p>IPv6 Example 8:</p>
<p>You have a tunnel that is not one of the supported types. Your tunnel uses UDP port 4444. The other end of the tunnel is 2001:cec792b4:1::44.</p> <pre>        #TYPE            ZONE    GATEWAY                GATEWAY ZONES
        generic:udp:4444 net     2001:cec792b4:1::44</pre> <p>IPv6 Example 9:</p>
<p>TINC tunnel where the remote gateways are not specified. If you wish to specify a list of gateways, you can do so in the GATEWAY column.</p> <pre>        #TYPE            ZONE    GATEWAY          GATEWAY ZONES
        tinc             net     ::/0</pre> <h2>FILES</h2>
<p>/etc/shorewall/tunnels</p>
<p>/etc/shorewall6/tunnels</p> <h2>SEE ALSO</h2>
<p><b>https://shorewall.org/configuration_file_basics.htm#Pairs</b>[3]</p>
<p><a href="/docs/linux/man/8-shorewall/">shorewall</a>(8)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>https://shorewall.org/VPNBasics.html</dd>
</dl>
<p>https://shorewall.org/VPNBasics.html</p>
<dl> 
<dt> 2.</dt> 
<dd>shorewall-exclusion</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall-exclusion.html</p>
<dl> 
<dt> 3.</dt> 
<dd>https://shorewall.org/configuration_file_basics.htm#Pairs</dd>
</dl>
<p>https://shorewall.org/configuration_file_basics.htm#Pairs</p>
