---
title: "org.freedesktop.network1(5)"
name: "org-freedesktop-network1"
section: "5"
letter: "o"
url: "/docs/linux/man/5-org-freedesktop-network1/"
description: "org.freedesktop.network1 – The D-Bus interface of systemd-networkd"
---

<p>org.freedesktop.network1 – The D-Bus interface of systemd-networkd</p> <h2>INTRODUCTION</h2>
<p><b>systemd-networkd.service</b>(8) is a system service that manages and configures network interfaces. This page describes the D-Bus interface.</p> <h2>THE MANAGER OBJECT</h2>
<p>The service exposes the following interfaces on the Manager object on the bus:</p>
 <pre>node /org/freedesktop/network1 {
  interface org.freedesktop.network1.Manager {
    methods:
      ListLinks(out a(iso) links);
      GetLinkByName(in  s name,
                    out i ifindex,
                    out o path);
      GetLinkByIndex(in  i ifindex,
                     out s name,
                     out o path);
      SetLinkNTP(in  i ifindex,
                 in  as servers);
      SetLinkDNS(in  i ifindex,
                 in  a(iay) addresses);
      SetLinkDNSEx(in  i ifindex,
                   in  a(iayqs) addresses);
      SetLinkDomains(in  i ifindex,
                     in  a(sb) domains);
      SetLinkDefaultRoute(in  i ifindex,
                          in  b enable);
      SetLinkLLMNR(in  i ifindex,
                   in  s mode);
      SetLinkMulticastDNS(in  i ifindex,
                          in  s mode);
      SetLinkDNSOverTLS(in  i ifindex,
                        in  s mode);
      SetLinkDNSSEC(in  i ifindex,
                    in  s mode);
      SetLinkDNSSECNegativeTrustAnchors(in  i ifindex,
                                        in  as names);
      RevertLinkNTP(in  i ifindex);
      RevertLinkDNS(in  i ifindex);
      RenewLink(in  i ifindex);
      ForceRenewLink(in  i ifindex);
      ReconfigureLink(in  i ifindex);
      Reload();
      DescribeLink(in  i ifindex,
                   out s json);
      Describe(out s json);
    properties:
      readonly s OperationalState = '...';
      readonly s CarrierState = '...';
      readonly s AddressState = '...';
      readonly s IPv4AddressState = '...';
      readonly s IPv6AddressState = '...';
      readonly s OnlineState = '...';
      @org.freedesktop.DBus.Property.EmitsChangedSignal(&quot;const&quot;)
      readonly t NamespaceId = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal(&quot;false&quot;)
      readonly u NamespaceNSID = ...;
  };
  interface org.freedesktop.DBus.Peer { ... };
  interface org.freedesktop.DBus.Introspectable { ... };
  interface org.freedesktop.DBus.Properties { ... };
};</pre> 

<p>Provides information about the manager.</p> <h3>Properties</h3>
<p><i>NamespaceId</i> contains the inode number of the network namespace that the network service runs in. A client may compare this with the inode number of its own network namespace to verify whether the service manages the same network namespace.</p>
<p><i>NamespaceNSID</i> contains the &quot;nsid&quot; identifier the kernel maintains for the network namespace, if there's one assigned.</p> <h2>LINK OBJECT</h2> <pre>node /org/freedesktop/network1/link/_1 {
  interface org.freedesktop.network1.Link {
    methods:
      SetNTP(in  as servers);
      SetDNS(in  a(iay) addresses);
      SetDNSEx(in  a(iayqs) addresses);
      SetDomains(in  a(sb) domains);
      SetDefaultRoute(in  b enable);
      SetLLMNR(in  s mode);
      SetMulticastDNS(in  s mode);
      SetDNSOverTLS(in  s mode);
      SetDNSSEC(in  s mode);
      SetDNSSECNegativeTrustAnchors(in  as names);
      RevertNTP();
      RevertDNS();
      Renew();
      ForceRenew();
      Reconfigure();
      Describe(out s json);
    properties:
      readonly s OperationalState = '...';
      readonly s CarrierState = '...';
      readonly s AddressState = '...';
      readonly s IPv4AddressState = '...';
      readonly s IPv6AddressState = '...';
      readonly s OnlineState = '...';
      readonly s AdministrativeState = '...';
      @org.freedesktop.DBus.Property.EmitsChangedSignal(&quot;false&quot;)
      readonly (tt) BitRates = ...;
  };
  interface org.freedesktop.DBus.Peer { ... };
  interface org.freedesktop.DBus.Introspectable { ... };
  interface org.freedesktop.DBus.Properties { ... };
};</pre> 

<p>Provides information about interfaces.</p> <h2>NETWORK OBJECT</h2> <pre>node /org/freedesktop/network1/network/_1 {
  interface org.freedesktop.network1.Network {
    properties:
      @org.freedesktop.DBus.Property.EmitsChangedSignal(&quot;const&quot;)
      readonly s Description = '...';
      @org.freedesktop.DBus.Property.EmitsChangedSignal(&quot;const&quot;)
      readonly s SourcePath = '...';
      @org.freedesktop.DBus.Property.EmitsChangedSignal(&quot;const&quot;)
      readonly as MatchMAC = ['...', ...];
      @org.freedesktop.DBus.Property.EmitsChangedSignal(&quot;const&quot;)
      readonly as MatchPath = ['...', ...];
      @org.freedesktop.DBus.Property.EmitsChangedSignal(&quot;const&quot;)
      readonly as MatchDriver = ['...', ...];
      @org.freedesktop.DBus.Property.EmitsChangedSignal(&quot;const&quot;)
      readonly as MatchType = ['...', ...];
      @org.freedesktop.DBus.Property.EmitsChangedSignal(&quot;const&quot;)
      readonly as MatchName = ['...', ...];
  };
  interface org.freedesktop.DBus.Peer { ... };
  interface org.freedesktop.DBus.Introspectable { ... };
  interface org.freedesktop.DBus.Properties { ... };
};</pre> 

<p>Provides information about .network files.</p> <h2>DHCP SERVER OBJECT</h2> <pre>node /org/freedesktop/network1/link/_1 {
  interface org.freedesktop.network1.DHCPServer {
    properties:
      readonly a(uayayayayt) Leases = [...];
      @org.freedesktop.DBus.Property.EmitsChangedSignal(&quot;const&quot;)
      readonly u PoolSize = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal(&quot;const&quot;)
      readonly u PoolOffset = ...;
  };
  interface org.freedesktop.DBus.Peer { ... };
  interface org.freedesktop.DBus.Introspectable { ... };
  interface org.freedesktop.DBus.Properties { ... };
  interface org.freedesktop.network1.Link { ... };
};</pre> 

<p>Provides information about the DHCP server. The <i>Leases</i> property contains the currently active leases. The <i>PoolSize</i> property contains the total number of addresses in the dynamic address pool. The <i>PoolOffset</i> property contains the offset from the subnet base address where the pool starts. These correspond to the <i>PoolSize=</i> and <i>PoolOffset=</i> settings in <b>systemd.network</b>(5). <b>UINT32_MAX</b> is used as a sentinel value for <i>PoolSize</i> and <i>PoolOffset</i> to indicate that the information is unavailable (i.e. no DHCP server is configured or the link is in relay mode), rather than a valid pool size or offset.</p> <h2>DHCPV4 CLIENT OBJECT</h2> <pre>node /org/freedesktop/network1/link/_1 {
  interface org.freedesktop.network1.DHCPv4Client {
    properties:
      readonly s State = '...';
  };
  interface org.freedesktop.DBus.Peer { ... };
  interface org.freedesktop.DBus.Introspectable { ... };
  interface org.freedesktop.DBus.Properties { ... };
  interface org.freedesktop.network1.Link { ... };
};</pre> 

<p>Provides information about DHCPv4 client status.</p> <h2>DHCPV6 CLIENT OBJECT</h2> <pre>node /org/freedesktop/network1/link/_1 {
  interface org.freedesktop.network1.DHCPv6Client {
    properties:
      readonly s State = '...';
  };
  interface org.freedesktop.DBus.Peer { ... };
  interface org.freedesktop.DBus.Introspectable { ... };
  interface org.freedesktop.DBus.Properties { ... };
  interface org.freedesktop.network1.Link { ... };
};</pre> 

<p>Provides information about DHCPv6 client status.</p> <h2>EXAMPLES</h2>
<p><b>Example 1. Introspect org.freedesktop.network1.Manager on the bus</b></p>
 <pre>$ gdbus introspect --system \
  --dest org.freedesktop.network1 \
  --object-path /org/freedesktop/network1</pre> <p><b>Example 2. Introspect org.freedesktop.network1.Link on the bus</b></p>
 <pre>$ gdbus introspect --system \
  --dest org.freedesktop.network1 \
  --object-path /org/freedesktop/network1/link/_11</pre> <h2>VERSIONING</h2>
<p>These D-Bus interfaces follow <b>the usual interface versioning guidelines</b>[1].</p> <h2>HISTORY</h2> <h3>DHCP Server Object</h3>
<p><i>PoolSize</i> and <i>PoolOffset</i> were added in version 261.</p> <h3>DHCPv4 Client Object</h3>
<p><i>State</i> was added in version 255.</p> <h3>DHCPv6 Client Object</h3>
<p><i>State</i> was added in version 255.</p> <h3>Manager Object</h3>
<p><i>NamespaceNSID</i> was added in version 256.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>systemd-networkd.service</b>(8), <b><a href="/docs/linux/man/1-networkctl/">networkctl</a></b>(1)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>the usual interface versioning guidelines</dd>
</dl>
<p>https://0pointer.de/blog/projects/versioning-dbus.html</p>
