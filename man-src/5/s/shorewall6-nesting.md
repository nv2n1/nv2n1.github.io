---

title: "shorewall6-nesting(5)"
name: "shorewall6-nesting"
section: "5"
letter: "s"
url: "/docs/linux/man/5-shorewall6-nesting/"
description: "nesting – Shorewall Nested Zones"
---

<p>nesting – Shorewall Nested Zones</p> <h2>SYNOPSIS</h2>
<pre><code>child-zone[:parent-zone[,parent-zone]...]</code></pre><h2>DESCRIPTION</h2>
<p>In <b>shorewall-zones</b>[1](5), a zone may be declared to be a sub-zone of one or more other zones using the above syntax. The <i>child-zone</i> may be neither the firewall zone nor a vserver zone. The firewall zone may not appear as a parent zone, although all vserver zones are handled as sub-zones of the firewall zone.</p>
<p>Where zones are nested, the CONTINUE policy in <b>shorewall-policy</b>[2](5) allows hosts that are within multiple zones to be managed under the rules of all of these zones.</p> <h2>EXAMPLE</h2>
<p>/etc/shorewall/zones:</p>
 <pre>        #ZONE    TYPE        OPTION
        fw       firewall
        net      ipv4
        sam:net  ipv4
        loc      ipv4</pre> <p>/etc/shorewall/interfaces:</p>
 <pre>        #ZONE     INTERFACE     BROADCAST     OPTIONS
        -         eth0          detect        dhcp,norfc1918
        loc       eth1          detect</pre> <p>/etc/shorewall/hosts:</p>
 <pre>        #ZONE     HOST(S)                     OPTIONS
        net       eth0:0.0.0.0/0
        sam       eth0:206.191.149.197</pre> <p>/etc/shorewall/policy:</p>
 <pre>        #SOURCE      DEST        POLICY       LOG LEVEL
        loc          net         ACCEPT
        sam          all         CONTINUE
        net          all         DROP         info
        all          all         REJECT       info</pre> <p>The second entry above says that when Sam is the client, connection requests should first be processed under rules where the source zone is sam and if there is no match then the connection request should be treated under rules where the source zone is net. It is important that this policy be listed BEFORE the next policy (net to all). You can have this policy generated for you automatically by using the IMPLICIT_CONTINUE option in <b>shorewall.conf</b>[3](5).</p>
<p>Partial /etc/shorewall/rules:</p>
 <pre>        #ACTION   SOURCE    DEST            PROTO    DPORT
        ...
        DNAT      sam       loc:192.168.1.3 tcp      ssh
        DNAT      net       loc:192.168.1.5 tcp      www
        ...</pre> <p>Given these two rules, Sam can connect to the firewall's internet interface with ssh and the connection request will be forwarded to 192.168.1.3. Like all hosts in the net zone, Sam can connect to the firewall's internet interface on TCP port 80 and the connection request will be forwarded to 192.168.1.5. The order of the rules is not significant. Sometimes it is necessary to suppress port forwarding for a sub-zone. For example, suppose that all hosts can SSH to the firewall and be forwarded to 192.168.1.5 EXCEPT Sam. When Sam connects to the firewall's external IP, he should be connected to the firewall itself. Because of the way that Netfilter is constructed, this requires two rules as follows:</p>
 <pre>        #ACTION   SOURCE    DEST            PROTO    DPORT
        ...
        ACCEPT+   sam       $FW             tcp      ssh
        DNAT      net       loc:192.168.1.3 tcp      ssh
        ...</pre> <p>The first rule allows Sam SSH access to the firewall. The second rule says that any clients from the net zone with the exception of those in the “sam” zone should have their connection port forwarded to 192.168.1.3. If you need to exclude more than one zone, simply use multiple ACCEPT+ rules. This technique also may be used when the ACTION is REDIRECT.</p>
<p>Care must be taken when nesting occurs as a result of the use of wildcard interfaces (interface names ends in '+').</p>
<p>Here's an example. /etc/shorewall/zones:</p>
<p>/etc/shorewall/interfaces:</p>
 <pre>        #ZONE    INTERFACE      BROADCAST        OPTIONS
        net      ppp0
        loc      eth1
        loc      ppp+
        dmz      eth2</pre> <p>Because the net zone is declared before the loc zone, net is an implicit sub-zone of loc and in the absence of a net-&gt;... CONTINUE policy, traffic from the net zone will not be passed through loc-&gt;... rules. But DNAT and REDIRECT rules are an exception!</p>

<p>•DNAT and REDIRECT rules generate two Netfilter rules: a 'nat' table rule that rewrites the destination IP address and/or port number, and a 'filter' table rule that ACCEPTs the rewritten connection.</p>

<p>•Policies only affect the 'filter' table.</p>
<p>As a consequence, the following rules will have unexpected behavior:</p>
 <pre>        #ACTION     SOURCE               DEST      PROTO        DPORT
        ACCEPT      net                  dmz       tcp          80
        REDIRECT    loc                  3128      tcp          80</pre> <p>The second rule is intended to redirect local web requests to a proxy running on the firewall and listening on TCP port 3128. But the 'nat' part of that rule will cause all connection requests for TCP port 80 arriving on interface ppp+ (including ppp0!) to have their destination port rewritten to 3128. Hence, the web server running in the DMZ will be inaccessible from the web.</p>
<p>The above problem can be corrected in several ways.</p>
<p>The preferred way is to use the <b>ifname</b> pppd option to change the 'net' interface to something other than ppp0. That way, it won't match ppp+.</p>
<p>If you are running Shorewall version 4.1.4 or later, a second way is to simply make the nested zones explicit:</p>
 <pre>        #ZONE    TYPE        OPTION
        fw       firewall
        loc      ipv4
        net:loc  ipv4
        dmz      ipv4</pre> <p>If you take this approach, be sure to set IMPLICIT_CONTINUE=No in shorewall.conf.</p>
<p>When using other Shorewall versions, another way is to rewrite the DNAT rule (assume that the local zone is entirely within 192.168.2.0/23):</p>
 <pre>        #ACTION     SOURCE                 DEST      PROTO      DPORT
        ACCEPT      net                    dmz       tcp        80
        REDIRECT    loc:192.168.2.0/23     3128      tcp        80</pre> <p>Another way is to restrict the definition of the loc zone:</p>
<p>/etc/shorewall/interfaces:</p>
 <pre>        #ZONE    INTERFACE      BROADCAST        OPTIONS
        net      ppp0
        loc      eth1
        -        ppp+
        dmz      eth2</pre> <p>/etc/shorewall/hosts:</p>
 <pre>        #ZONE    HOST(S)             OPTIONS
        loc      ppp+:192.168.2.0/23</pre> <h2>FILES</h2>
<p>/etc/shorewall/zones</p>
<p>/etc/shorewall/interfaces</p>
<p>/etc/shorewall/hosts</p>
<p>/etc/shorewall/policy</p>
<p>/etc/shorewall/rules</p>
<p>/etc/shorewall6/zones</p>
<p>/etc/shorewall6/interfaces</p>
<p>/etc/shorewall6/hosts</p>
<p>/etc/shorewall6/policy</p>
<p>/etc/shorewall6/rules</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-shorewall/">shorewall</a>(8), <a href="/docs/linux/man/5-shorewall-accounting/">shorewall-accounting</a>(5), <a href="/docs/linux/man/5-shorewall-actions/">shorewall-actions</a>(5), <a href="/docs/linux/man/5-shorewall-blacklist/">shorewall-blacklist</a>(5), <a href="/docs/linux/man/5-shorewall-hosts/">shorewall-hosts</a>(5), shorewall_interfaces(5), <a href="/docs/linux/man/5-shorewall-ipsets/">shorewall-ipsets</a>(5), <a href="/docs/linux/man/5-shorewall-maclist/">shorewall-maclist</a>(5), <a href="/docs/linux/man/5-shorewall-masq/">shorewall-masq</a>(5), <a href="/docs/linux/man/5-shorewall-nat/">shorewall-nat</a>(5), <a href="/docs/linux/man/5-shorewall-netmap/">shorewall-netmap</a>(5), <a href="/docs/linux/man/5-shorewall-params/">shorewall-params</a>(5), <a href="/docs/linux/man/5-shorewall-policy/">shorewall-policy</a>(5), <a href="/docs/linux/man/5-shorewall-providers/">shorewall-providers</a>(5), <a href="/docs/linux/man/5-shorewall-proxyarp/">shorewall-proxyarp</a>(5), <a href="/docs/linux/man/5-shorewall-rtrules/">shorewall-rtrules</a>(5), <a href="/docs/linux/man/5-shorewall-routestopped/">shorewall-routestopped</a>(5), <a href="/docs/linux/man/5-shorewall-rules/">shorewall-rules</a>(5), <a href="/docs/linux/man/5-shorewall-conf/">shorewall.conf</a>(5), <a href="/docs/linux/man/5-shorewall-secmarks/">shorewall-secmarks</a>(5), <a href="/docs/linux/man/5-shorewall-tcclasses/">shorewall-tcclasses</a>(5), <a href="/docs/linux/man/5-shorewall-tcdevices/">shorewall-tcdevices</a>(5), <a href="/docs/linux/man/5-shorewall-mangle/">shorewall-mangle</a>(5), <a href="/docs/linux/man/5-shorewall-tos/">shorewall-tos</a>(5), <a href="/docs/linux/man/5-shorewall-tunnels/">shorewall-tunnels</a>(5), <a href="/docs/linux/man/5-shorewall-zones/">shorewall-zones</a>(5)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>shorewall-zones</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall-zones.html</p>
<dl> 
<dt> 2.</dt> 
<dd>shorewall-policy</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall-policy.html</p>
<dl> 
<dt> 3.</dt> 
<dd>shorewall.conf</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall.conf.html</p>
