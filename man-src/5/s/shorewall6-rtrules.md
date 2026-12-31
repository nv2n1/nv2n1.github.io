---
title: "shorewall6-rtrules(5)"
name: "shorewall6-rtrules"
section: "5"
letter: "s"
url: "/docs/linux/man/5-shorewall6-rtrules/"
description: "rtrules – Shorewall Routing Rules file"
---

<p>rtrules – Shorewall Routing Rules file</p> <h2>SYNOPSIS</h2>
<pre><code>/etc/shorewall[6]/rtrules</code></pre><h2>DESCRIPTION</h2>
<p>Entries in this file cause traffic to be routed to one of the providers listed in <b>shorewall-providers</b>[1](5).</p>
<p>The columns in the file are as follows.</p>
<p><b>SOURCE</b> (Optional) - {<b>-</b>|[&amp;]<i>interface</i>|<i>address</i>|<i>interface</i>:<i>address</i>}</p>
<p>An ip <i>address</i> (network or host) that matches the source IP address in a packet. May also be specified as an <i>interface</i> name optionally followed by &quot;:&quot; and an address. If the device <b>lo</b> is specified, the packet must originate from the firewall itself.</p><p>Beginning with Shorewall 4.5.0, you may specify &amp;<i>interface</i> in this column to indicate that the source is the primary IP address of the named interface.</p>
<p>Beginning with Shorewall 4.6.8, you may specify a comma-separated list of addresses in this column.</p> <p><b>DEST</b> (Optional) - {<b>-</b>|<i>address</i>}</p>
<p>An ip address (network or host) that matches the destination IP address in a packet.</p><p>If you choose to omit either <b>SOURCE</b> or <b>DEST</b>, place &quot;-&quot; in that column. Note that you may not omit both <b>SOURCE</b> and <b>DEST</b>.</p>
<p>Beginning with Shorewall 4.6.8, you may specify a comma-separated list of addresses in this column.</p> <p><b>PROVIDER</b> - {<i>provider-name</i>|<i>provider-number</i>|<b>main</b>}</p>
<p>The provider to route the traffic through. May be expressed either as the provider name or the provider number. May also be <b>main</b> or 254 for the main routing table. This can be used in combination with VPN tunnels, see example 2 below.</p>
<p><b>PRIORITY</b> - <i>priority</i><b>[!]</b></p>
<p>The rule's numeric <i>priority</i> which determines the order in which the rules are processed. Rules with equal priority are applied in the order in which they appear in the file.</p><p>1000-1999</p>
<p>Before Shorewall-generated 'MARK' rules</p>
<p>11000-11999</p>
<p>After 'MARK' rules but before Shorewall-generated rules for ISP interfaces.</p>
<p>26000-26999</p>
<p>After ISP interface rules but before 'default' rule.</p>
<p>Beginning with Shorewall 5.0.2, the priority may be followed optionally by an exclaimation mark (&quot;!&quot;). This causes the rule to remain in place if the interface is disabled.</p>

<p><br/>
<b>Caution</b>
<br/>
Be careful when using rules of the same PRIORITY as some unexpected behavior can occur when multiple rules have the same SOURCE. For example, in the following rules, the second rule overwrites the first unless the priority in the second is changed to 19001 or higher:</p> <pre>10.10.0.0/24    192.168.5.6 provider1 19000
10.10.0.0/24    -           provider2 19000</pre>  <p><b>MARK - {-|</b><b></b><i>mark</i><b>[/</b><b></b><i>mask</i><b>]}</b></p>
<p>Optional -- added in Shorewall 4.4.25. For this rule to be applied to a packet, the packet's mark value must match the <i>mark</i> when logically anded with the <i>mask</i>. If a <i>mask</i> is not supplied, Shorewall supplies a suitable provider mask.</p> <h2>EXAMPLES</h2>
<p>Example 1:</p>
<p>You want all traffic coming in on eth1 to be routed to the ISP1 provider.</p> <pre>        #SOURCE                 DEST            PROVIDER        PRIORITY      MASK
        eth1                    -               ISP1            1000</pre> <p>IPv4 Example 2:</p>
<p>You use OpenVPN (routed setup /tunX) in combination with multiple providers. In this case you have to set up a rule to ensure that the OpenVPN traffic is routed back through the tunX interface(s) rather than through any of the providers. 10.8.0.0/24 is the subnet chosen in your OpenVPN configuration (server 10.8.0.0 255.255.255.0).</p> <pre>         #SOURCE                 DEST            PROVIDER        PRIORITY     MASK
         -                       10.8.0.0/24     main            1000</pre> <h2>FILES</h2>
<p>/etc/shorewall/rtrules</p>
<p>/etc/shorewall6/rtrules</p> <h2>SEE ALSO</h2>
<p><b>https://shorewall.org/MultiISP.html</b>[2]</p>
<p><b>https://shorewall.org/configuration_file_basics.htm#Pairs</b>[3]</p>
<p><a href="/docs/linux/man/8-shorewall/">shorewall</a>(8)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>shorewall-providers</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall-providers.html</p>
<dl> 
<dt> 2.</dt> 
<dd>https://shorewall.org/MultiISP.html</dd>
</dl>
<p>https://shorewall.org/MultiISP.html</p>
<dl> 
<dt> 3.</dt> 
<dd>https://shorewall.org/configuration_file_basics.htm#Pairs</dd>
</dl>
<p>https://shorewall.org/configuration_file_basics.htm#Pairs</p>
