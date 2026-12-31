---
title: "shorewall6-providers(5)"
name: "shorewall6-providers"
section: "5"
letter: "s"
url: "/docs/linux/man/5-shorewall6-providers/"
description: "providers – Shorewall Providers file"
---

<p>providers – Shorewall Providers file</p> <h2>SYNOPSIS</h2>
<pre><code>/etc/shorewall/providers</code></pre><h2>DESCRIPTION</h2>
<p>This file is used to define additional routing tables. You will want to define an additional table if:</p>

<p>•You have connections to more than one ISP or multiple connections to the same ISP</p>

<p>•You run Squid as a transparent proxy on a host other than the firewall.</p>

<p>•You have other requirements for policy routing.</p>
<p>Each entry in the file defines a single routing table.</p>
<p>If you wish to omit a column entry but want to include an entry in the next column, use &quot;-&quot; for the omitted entry.</p>
<p>The columns in the file are as follows.</p>
<p><b>NAME</b> - <i>name</i></p>
<p>The provider <i>name</i>. Must be a valid shell variable name. The names 'local', 'main', 'default' and 'unspec' are reserved and may not be used as provider names.</p>
<p><b>NUMBER</b> - <i>number</i></p>
<p>The provider number -- a number between 1 and 15. Each provider must be assigned a unique value.</p>
<p><b>MARK</b> (Optional) - <i>value</i></p>
<p>A FWMARK <i>value</i> used in your <b><a href="/docs/linux/man/5-shorewall-mangle/">shorewall-mangle</a>(5)</b>[1] file to direct packets to this provider.</p><p>If PROVIDER_OFFSET is non-zero in <b><a href="/docs/linux/man/5-shorewall-conf/">shorewall.conf</a>(5)</b>[2], then the value must be a multiple of 2^^PROVIDER_OFFSET. In all cases, the number of significant bits may not exceed PROVIDER_OFFSET + PROVIDER_BITS.</p> <p><b>DUPLICATE</b> - <i>routing-table-name</i></p>
<p>The name of an existing table to duplicate to create this routing table. May be <b>main</b> or the name of a previously listed provider. You may select only certain entries from the table to copy by using the COPY column below. This column should contain a dash (&quot;-') when USE_DEFAULT_RT=Yes in <b><a href="/docs/linux/man/5-shorewall-conf/">shorewall.conf</a>(5)</b>[2].</p>
<p><b>INTERFACE</b> - <i>interface</i>[:<i>address</i>]</p>
<p>The name of the network interface to the provider. Must be listed in <b><a href="/docs/linux/man/5-shorewall-interfaces/">shorewall-interfaces</a>(5)</b>[3]. In general, that interface should not have the <b>proxyarp</b> or <b>proxyndp</b> option specified unless <b>loose</b> is given in the OPTIONS column of this entry.</p>
<p><br/>
<b>Important</b>
<br/>
For IPv6, if the interface is an Ethernet device and an IP address is supplied, it should be the upstream router's link-level address, not its global address.</p>
<p>Where more than one provider is serviced through a single interface, the <i>interface</i> must be followed by a colon and the IP <i>address</i> of the interface that is supplied by the associated provider.</p>
<p><b>GATEWAY</b> - {<b>-</b>|<i>address</i>[,<i>mac</i>]|<b>detect|none</b>}</p>
<p>The IP address of the provider's gateway router. Beginning with Shorewall 4.6.2, you may also specify the MAC address of the gateway when there are multiple providers serviced through the same interface. When the MAC is not specified, Shorewall will detect the MAC during firewall start or restart.</p><p>You can enter <b>detect</b> here and Shorewall will attempt to detect the gateway automatically.</p>
<p>Beginning with Shorewall 5.0.6, you may also enter <b>none</b>. This causes creation of a routing table with no default route in it.</p>
<p>For PPP devices, you may omit this column.</p> <p><b>OPTIONS</b> (Optional) - [<b>-</b>|<i>option</i>[<b>,</b><i>option</i>]...]</p>
<p>A comma-separated list selected from the following. The order of the options is not significant but the list may contain no embedded white-space.</p><p>autosrc</p>
<p>Added in Shorewall 4.5.17. Causes a host route to the provider's gateway router to be added to the provider's routing table. This is the default behavior unless overridden by a following <b>noautosrc</b> option.</p>
<p><b>track</b></p>
<p>If specified, inbound connections on this interface are to be tracked so that responses may be routed back out this same interface.</p><p>You want to specify <b>track</b> if internet hosts will be connecting to local servers through this provider.</p>
<p>Beginning with Shorewall 4.4.3, <b>track</b> defaults to the setting of the TRACK_PROVIDERS option in <b>shorewall.conf</b>[2] (5). If you set TRACK_PROVIDERS=Yes and want to override that setting for an individual provider, then specify <b>notrack</b> (see below).</p> <p><b>balance[=</b><b></b><i>weight</i><b>]</b></p>
<p>The providers that have <b>balance</b> specified will get outbound traffic load-balanced among them. By default, all interfaces with <b>balance</b> specified will have the same weight (1). You can change the weight of an interface by specifying <b>balance=</b><i>weight</i> where <i>weight</i> is the weight of the route out of this interface.</p><p>Prior to Shorewall 5.1.1, when USE_DEFAULT_RT=Yes, <b>balance=1</b> is assumed unless the <b>fallback</b>, <b>loose</b>, <b>load</b> or <b>tproxy</b> option is specified. Beginning with Shorewall 5.1.1, when BALANCE_PROVIDERS=Yes, <b>balance=1</b> is assumed unless the <b>fallback</b>, <b>loose</b>, <b>load</b> or <b>tproxy</b> option is specified.I</p>

<p><br/>
<b>Caution</b>
<br/>
In IPV6, the <b>balance</b> option does not cause balanced default routes to be created; it rather causes a sequence of default routes with different metrics to be created.</p> <p><b>loose</b></p>
<p>Shorewall normally adds a routing rule for each IP address on an interface which forces traffic whose source is that IP address to be sent using the routing table for that interface. Setting <b>loose</b> prevents creation of such rules on this interface.</p>
<p><b>load=</b><b></b><i>probability</i></p>
<p>Added in Shorewall 4.6.0. This option provides an alternative method of load balancing based on probabilities. Providers to be balanced are given a <i>probability</i> (a number 0 &gt; n &gt;= 1) with up to 8 digits to the right of the decimal point. Beginning with Shorewall 4.6.10, a warning is issued if the sum of the probabilities is not 1.00000000.</p>
<p><b>noautosrc</b></p>
<p>Added in Shorewall 4.5.17. Prevents the addition of a host route to the provider's gateway router from being added to the provider's routing table. This option must be used with caution as it can cause start and restart failures.</p>
<p><b>notrack</b></p>
<p>Added in Shorewall 4.4.3. When specified, turns off <b>track</b>.</p>
<p><b>optional (deprecated for use with providers that do not share an interface)</b></p>
<p>If the interface named in the INTERFACE column is not up and configured with an IPv4 address then ignore this provider. If not specified, the value of the <b>optional</b> option for the INTERFACE in <b><a href="/docs/linux/man/5-shorewall-interfaces/">shorewall-interfaces</a>(5)</b>[3] is assumed. Use of that option is preferred to this one, unless an <i>address</i> is provider in the INTERFACE column.</p>
<p><b>primary</b></p>
<p>Added in Shorewall 4.6.6, <b>primary</b> is equivalent to <b>balance=1</b> and is preferred when the remaining providers specify <b>fallback</b> or <b>tproxy</b>.</p>
<p><b>src=</b><i>source-address</i></p>
<p>Specifies the source address to use when routing to this provider and none is known (the local client has bound to the 0 address). May not be specified when an <i>address</i> is given in the INTERFACE column. If this option is not used, Shorewall substitutes the primary IP address on the interface named in the INTERFACE column.</p>
<p><b>mtu=</b><i>number</i></p>
<p>Specifies the MTU when forwarding through this provider. If not given, the MTU of the interface named in the INTERFACE column is assumed.</p>
<p><b>fallback[=</b><b></b><i>weight</i><b>]</b></p>
<p>Indicates that a default route through the provider should be added to the default routing table (table 253). If a <i>weight</i> is given, a balanced route is added with the weight of this provider equal to the specified <i>weight</i>. If the option is given without a <i>weight</i>, a separate default route is added through the provider's gateway; the route has a metric equal to the provider's NUMBER.</p><p>Prior to Shorewall 4.4.24, the option is ignored with a warning message if USE_DEFAULT_RT=Yes in shorewall.conf.</p>

<p><br/>
<b>Caution</b>
<br/>
In IPV6, specifying the <b>fallback</b> option on multiple providers does not cause balanced fallback routes to be created; it rather causes a sequence of fallback routes with different metrics to be created.</p> <p><b>tproxy</b></p>
<p>Added in Shorewall 4.5.4. Used for supporting the TPROXY action in <a href="/docs/linux/man/5-shorewall-mangle/">shorewall-mangle</a>(5). See <b>https://shorewall.org/Shorewall_Squid_Usage.html</b>[4]. When specified, the MARK, DUPLICATE and GATEWAY columns should be empty, INTERFACE should be set to 'lo' and <b>tproxy</b> should be the only OPTION. Only one <b>tproxy</b> provider is allowed.</p>
<p><b>hostroute</b></p>
<p>Added in Shorewall 4.5.21. This is the default behavior that results in a host route to the defined <b>GATEWAY</b> being inserted into the main routing table and into the provider's routing table. <b>hostroute</b> is required for older distributions but <b>nohostroute</b> (below) is appropriate for recent distributions. <b>hostroute</b> may interfere with Zebra's ability to add routes on some distributions such as Debian 7. This option defaults to on when BALANCE_PROVIDERS=Yes, in <b><a href="/docs/linux/man/5-shorewall-conf/">shorewall.conf</a>(5)</b>[2].</p>
<p><b>nohostroute</b></p>
<p>Added in Shorewall 4.5.21. nohostroute inhibits addition of a host route to the defined <b>GATEWAY</b> being inserted into the main routing table and into the provider's routing table. <b>nohostroute</b> is not appropriate for older distributions but is appropriate for recent distributions. <b>nohostroute</b> allows Zebra's to correctly add routes on some distributions such as Debian 7. This option defaults to off when BALANCE_PROVIDERS=Yes, in <b><a href="/docs/linux/man/5-shorewall-conf/">shorewall.conf</a>(5)</b>[2].</p>
<p><b>persistent</b></p>
<p>Added in Shorewall 5.0.2 and alters the behavior of the <b>disable</b> command:</p>
<p>•The provider's routing table still contains the apprioriate default route.</p>

<p>•Unless the <b>noautosrc</b> option is specified, routing rules are generated to route traffic from the interfaces address(es) out of the provider's routing table.</p>

<p>•Persistent routing rules in <b><a href="/docs/linux/man/5-shorewall-rtrules/">shorewall-rtrules</a>(5)</b>[5] are present.</p>

<p><br/>
<b>Note</b>
<br/>
The generated script will attempt to reenable a disabled persistent provider during execution of the <b>start</b>, <b>restart</b> and <b>reload</b> commands. When <b>persistent</b> is not specified, only the <b>enable</b> and <b>reenable</b> commands can reenable the provider.</p> 
<p><br/>
<b>Important</b>
<br/>
RESTORE_DEFAULT_ROUTE=Yes in shorewall[6].conf is not recommended when the <b>persistent</b> option is used, as restoring default routes to the main routing table can prevent link status monitors such as foolsm from correctly detecting non-working providers.</p> <p><b>COPY</b> - [{<b>none</b>|<i>interface</i><b>[,</b><i>interface</i>]...}]</p>
<p>A comma-separated list of other interfaces on your firewall. Wildcards specified using an asterisk (&quot;*&quot;) are permitted (e.g., tun* ). Usually used only when DUPLICATE is <b>main</b>. Only copy routes through INTERFACE and through interfaces listed here. If you only wish to copy routes through INTERFACE, enter <b>none</b> in this column.</p><p>Beginning with Shorewall 4.5.17, blackhole, unreachable and prohibit routes are no longer copied by default but may be copied by including <b>blackhole</b>,<b>unreachable</b> and <b>prohibit</b> respectively in the COPY list.</p> <h2>EXAMPLES</h2>
<p>IPv4 Example 1:</p>
<p>You run squid in your DMZ on IP address 192.168.2.99. Your DMZ interface is eth2</p> <pre>        #NAME   NUMBER  MARK DUPLICATE  INTERFACE GATEWAY       OPTIONS
        Squid   1       1    -          eth2      192.168.2.99  -</pre> <p>IPv4 Example 2:</p>
<p>eth0 connects to ISP 1. The IP address of eth0 is 206.124.146.176 and the ISP's gateway router has IP address 206.124.146.254.</p><p>eth1 connects to ISP 2. The IP address of eth1 is 130.252.99.27 and the ISP's gateway router has IP address 130.252.99.254.</p>
<p>eth2 connects to a local network.</p>
 <pre>        #NAME NUMBER MARK DUPLICATE INTERFACE GATEWAY          OPTIONS            COPY
        ISP1  1       1    main      eth0      206.124.146.254 track,balance      eth2
        ISP2  2       2    main      eth1      130.252.99.254  track,balance      eth2</pre> <p>IPv6 Example 1:</p>
<p>You run squid in your DMZ on IP address 2002:ce7c:92b4:1::2. Your DMZ interface is eth2</p> <pre>        #NAME   NUMBER  MARK DUPLICATE  INTERFACE GATEWAY              OPTIONS
        Squid   1       1    -          eth2      2002:ce7c:92b4:1::2  -</pre> <p>IPv6 Example 2:</p>
<p>eth0 connects to ISP 1. The ISP's gateway router has IP address 2001:ce7c:92b4:1::2.</p><p>eth1 connects to ISP 2. The ISP's gateway router has IP address 2001:d64c:83c9:12::8b.</p>
<p>eth2 connects to a local network.</p>
 <pre>        #NAME NUMBER MARK DUPLICATE INTERFACE GATEWAY               OPTIONS    COPY
        ISP1  1       1    main      eth0     2001:ce7c:92b4:1::2   track      eth2
        ISP2  2       2    main      eth1     2001:d64c:83c9:12::8b track      eth2</pre> <h2>FILES</h2>
<p>/etc/shorewall/providers</p>
<p>/etc/shorewall6/providers</p> <h2>SEE ALSO</h2>
<p><b>https://shorewall.org/MultiISP.html</b>[6]</p>
<p><b>https://shorewall.org/configuration_file_basics.htm#Pairs</b>[7]</p>
<p><a href="/docs/linux/man/8-shorewall/">shorewall</a>(8)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd><a href="/docs/linux/man/5-shorewall-mangle/">shorewall-mangle</a>(5)</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall-mangle.html</p>
<dl> 
<dt> 2.</dt> 
<dd><a href="/docs/linux/man/5-shorewall-conf/">shorewall.conf</a>(5)</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall.conf.html</p>
<dl> 
<dt> 3.</dt> 
<dd><a href="/docs/linux/man/5-shorewall-interfaces/">shorewall-interfaces</a>(5)</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall-interfaces.html</p>
<dl> 
<dt> 4.</dt> 
<dd>https://shorewall.org/Shorewall_Squid_Usage.html</dd>
</dl>
<p>https://shorewall.org/Shorewall_Squid_Usage.html</p>
<dl> 
<dt> 5.</dt> 
<dd><a href="/docs/linux/man/5-shorewall-rtrules/">shorewall-rtrules</a>(5)</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall-rtrules.html</p>
<dl> 
<dt> 6.</dt> 
<dd>https://shorewall.org/MultiISP.html</dd>
</dl>
<p>https://shorewall.org/MultiISP.html</p>
<dl> 
<dt> 7.</dt> 
<dd>https://shorewall.org/configuration_file_basics.htm#Pairs</dd>
</dl>
<p>https://shorewall.org/configuration_file_basics.htm#Pairs</p>
