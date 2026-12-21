---
title: "rtnetlink(7)"
name: "rtnetlink"
section: "7"
letter: "r"
url: "/docs/linux/man/7-rtnetlink/"
description: "rtnetlink – Linux routing socket"
---

<p>rtnetlink – Linux routing socket</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;asm/types.h&gt;
#include &lt;linux/if_link.h&gt;
#include &lt;linux/netlink.h&gt;
#include &lt;linux/rtnetlink.h&gt;
#include &lt;sys/socket.h&gt;
rtnetlink_socket = socket(AF_NETLINK, int socket_type, NETLINK_ROUTE);</code></pre><h2>DESCRIPTION</h2>
<p>Rtnetlink allows the kernel's routing tables to be read and altered. It is used within the kernel to communicate between various subsystems, though this usage is not documented here, and for communication with user-space programs. Network routes, IP addresses, link parameters, neighbor setups, queueing disciplines, traffic classes and packet classifiers may all be controlled through <b>NETLINK_ROUTE</b> sockets. It is based on netlink messages; see <b><a href="/docs/linux/man/7-netlink/">netlink</a></b>(7) for more information.</p> <h3>Routing attributes</h3>
<p>Some rtnetlink messages have optional attributes after the initial header:</p>

<pre>struct rtattr {
    unsigned short rta_len;    /* Length of option */
    unsigned short rta_type;   /* Type of option */
    /* Data follows */
};
</pre><p>These attributes should be manipulated using only the RTA_* macros or libnetlink, see <b><a href="/docs/linux/man/3-rtnetlink/">rtnetlink</a></b>(3).</p> <h3>Messages</h3>
<p>Rtnetlink consists of these message types (in addition to standard netlink messages):</p>
<dl> 
<dt><b>RTM_NEWLINK</b></dt> 
 
<dt><b>RTM_DELLINK</b></dt> 
 
<dt><b>RTM_GETLINK</b></dt> 
<dd>Create, remove, or get information about a specific network interface. These messages contain an <i>ifinfomsg</i> structure followed by a series of <i>rtattr</i> structures.</dd>
<dd> <pre>struct ifinfomsg {
    unsigned char  ifi_family; /* AF_UNSPEC */
    unsigned short ifi_type;   /* Device type */
    int            ifi_index;  /* Interface index */
    unsigned int   ifi_flags;  /* Device flags  */
    unsigned int   ifi_change; /* change mask */
};
    </pre> </dd> 
 
<dd><i>ifi_flags</i> contains the device flags, see <b><a href="/docs/linux/man/7-netdevice/">netdevice</a></b>(7); <i>ifi_index</i> is the unique interface index (since Linux 3.7, it is possible to feed a nonzero value with the <b>RTM_NEWLINK</b> message, thus creating a link with the given <i>ifindex</i>); <i>ifi_change</i> is a mask specifying which bits of <i>ifi_flags</i> should be applied to the device. <table> <tr> <td colspan="3" style="text-align: center;">Routing attributes</td> </tr> <tr style="border-bottom-style: solid;"> <td><b>rta_type</b></td> <td>Value type</td> <td>Description</td> </tr> <tr> <td><b>IFLA_UNSPEC</b></td> <td>-</td> <td>unspecified</td> </tr> <tr> <td><b>IFLA_ADDRESS</b></td> <td>hardware address</td> <td>interface L2 address</td> </tr> <tr> <td><b>IFLA_BROADCAST</b></td> <td>hardware address</td> <td>L2 broadcast address</td> </tr> <tr> <td><b>IFLA_IFNAME</b></td> <td>asciiz string</td> <td>Device name</td> </tr> <tr> <td><b>IFLA_MTU</b></td> <td>unsigned int</td> <td>MTU of the device</td> </tr> <tr> <td><b>IFLA_LINK</b></td> <td>int</td> <td>Link type</td> </tr> <tr> <td><b>IFLA_QDISC</b></td> <td>asciiz string</td> <td>Queueing discipline</td> </tr> <tr> <td><b>IFLA_STATS</b></td> <td>see below</td> <td>Interface Statistics</td> </tr> <tr> <td><b>IFLA_PERM_ADDRESS</b></td> <td>hardware address</td> <td>hardware address provided by device (since Linux 5.5)</td> </tr> </table> </dd> 
 
<dd>The value type for <b>IFLA_STATS</b> is <i>struct rtnl_link_stats</i> (<i>struct net_device_stats</i> in Linux 2.4 and earlier).</dd></dl>
<dl> 
<dt><b>RTM_NEWADDR</b></dt> 
 
<dt><b>RTM_DELADDR</b></dt> 
 
<dt><b>RTM_GETADDR</b></dt> 
<dd>Add, remove, or receive information about an IP address associated with an interface. In Linux 2.2, an interface can carry multiple IP addresses, this replaces the alias device concept in Linux 2.0. In Linux 2.2, these messages support IPv4 and IPv6 addresses. They contain an <i>ifaddrmsg</i> structure, optionally followed by <i>rtattr</i> routing attributes.</dd>
<dd> <pre>struct ifaddrmsg {
    unsigned char ifa_family;    /* Address type */
    unsigned char ifa_prefixlen; /* Prefixlength of address */
    unsigned char ifa_flags;     /* Address flags */
    unsigned char ifa_scope;     /* Address scope */
    unsigned int  ifa_index;     /* Interface index */
};
    </pre> </dd> 
 
<dd><i>ifa_family</i> is the address family type (currently <b>AF_INET</b> or <b>AF_INET6</b>), <i>ifa_prefixlen</i> is the length of the address mask of the address if defined for the family (like for IPv4), <i>ifa_scope</i> is the address scope, <i>ifa_index</i> is the interface index of the interface the address is associated with. <i>ifa_flags</i> is a flag word of <b>IFA_F_SECONDARY</b> for secondary address (old alias interface), <b>IFA_F_PERMANENT</b> for a permanent address set by the user and other undocumented flags. <table> <tr> <td colspan="3" style="text-align: center;">Attributes</td> </tr> <tr style="border-bottom-style: solid;"> <td><b>rta_type</b></td> <td>Value type</td> <td>Description</td> </tr> <tr> <td><b>IFA_UNSPEC</b></td> <td>-</td> <td>unspecified</td> </tr> <tr> <td><b>IFA_ADDRESS</b></td> <td>raw protocol address</td> <td>interface address</td> </tr> <tr> <td><b>IFA_LOCAL</b></td> <td>raw protocol address</td> <td>local address</td> </tr> <tr> <td><b>IFA_LABEL</b></td> <td>asciiz string</td> <td>name of the interface</td> </tr> <tr> <td><b>IFA_BROADCAST</b></td> <td>raw protocol address</td> <td>broadcast address</td> </tr> <tr> <td><b>IFA_ANYCAST</b></td> <td>raw protocol address</td> <td>anycast address</td> </tr> <tr> <td><b>IFA_CACHEINFO</b></td> <td>struct ifa_cacheinfo</td> <td>Address information</td> </tr> </table> </dd> 
 
<dd> <pre>struct ifa_cacheinfo {
    __u32 ifa_prefered; // Preferred lifetime remaining, in seconds
    __u32 ifa_valid;    // Valid lifetime remaining, in seconds
    __u32 cstamp;       // Creation timestamp, in centiseconds
    __u32 tstamp;       // Update timestamp, in centiseconds
};
    </pre> </dd> 
 
<dd><i>ifa_valid</i> cannot be zero, and <i>ifa_prefered</i> cannot be greater than <i>ifa_valid</i>. A value of <b>UINT32_MAX</b> represents an infinite lifetime.</dd></dl>
<dl> 
<dt><b>RTM_NEWROUTE</b></dt> 
 
<dt><b>RTM_DELROUTE</b></dt> 
 
<dt><b>RTM_GETROUTE</b></dt> 
<dd>Create, remove, or receive information about a network route. These messages contain an <i>rtmsg</i> structure with an optional sequence of <i>rtattr</i> structures following. For <b>RTM_GETROUTE</b>, setting <i>rtm_dst_len</i> and <i>rtm_src_len</i> to 0 means you get all entries for the specified routing table. For the other fields, except <i>rtm_table</i> and <i>rtm_protocol</i>, 0 is the wildcard.</dd>
<dd> <pre>struct rtmsg {
    unsigned char rtm_family;   /* Address family of route */
    unsigned char rtm_dst_len;  /* Length of destination */
    unsigned char rtm_src_len;  /* Length of source */
    unsigned char rtm_tos;      /* TOS filter */
    unsigned char rtm_table;    /* Routing table ID;
                                   see RTA_TABLE below */
    unsigned char rtm_protocol; /* Routing protocol; see below */
    unsigned char rtm_scope;    /* See below */
    unsigned char rtm_type;     /* See below */
    unsigned int  rtm_flags;
};
    </pre> <table> <tr style="border-bottom-style: solid;"> <td><b>rtm_type</b></td> <td>Route type</td> </tr> <tr> <td><b>RTN_UNSPEC</b></td> <td>unknown route</td> </tr> <tr> <td><b>RTN_UNICAST</b></td> <td>a gateway or direct route</td> </tr> <tr> <td><b>RTN_LOCAL</b></td> <td>a local interface route</td> </tr> <tr> <td><b>RTN_BROADCAST</b></td> <td>a local broadcast route (sent as a broadcast)</td> </tr> <tr> <td><b>RTN_ANYCAST</b></td> <td>a local broadcast route (sent as a unicast)</td> </tr> <tr> <td><b>RTN_MULTICAST</b></td> <td>a multicast route</td> </tr> <tr> <td><b>RTN_BLACKHOLE</b></td> <td>a packet dropping route</td> </tr> <tr> <td><b>RTN_UNREACHABLE</b></td> <td>an unreachable destination</td> </tr> <tr> <td><b>RTN_PROHIBIT</b></td> <td>a packet rejection route</td> </tr> <tr> <td><b>RTN_THROW</b></td> <td>continue routing lookup in another table</td> </tr> <tr> <td><b>RTN_NAT</b></td> <td>a network address translation rule</td> </tr> <tr> <td><b>RTN_XRESOLVE</b></td> <td>refer to an external resolver (not implemented)</td> </tr> </table> <table> <tr style="border-bottom-style: solid;"> <td><b>rtm_protocol</b></td> <td>Route origin</td> </tr> <tr> <td><b>RTPROT_UNSPEC</b></td> <td>unknown</td> </tr> <tr> <td><b>RTPROT_REDIRECT</b></td> <td>by an ICMP redirect (currently unused)</td> </tr> <tr> <td><b>RTPROT_KERNEL</b></td> <td>by the kernel</td> </tr> <tr> <td><b>RTPROT_BOOT</b></td> <td>during boot</td> </tr> <tr> <td><b>RTPROT_STATIC</b></td> <td>by the administrator</td> </tr> </table> </dd> 
 
<dd>Values larger than <b>RTPROT_STATIC</b> are not interpreted by the kernel, they are just for user information. They may be used to tag the source of a routing information or to distinguish between multiple routing daemons. See <i>&lt;linux/rtnetlink.h&gt;</i> for the routing daemon identifiers which are already assigned.</dd> 
 
<dd><i>rtm_scope</i> is the distance to the destination: <table> <tr> <td><b>RT_SCOPE_UNIVERSE</b></td> <td>global route</td> </tr> <tr> <td><b>RT_SCOPE_SITE</b></td> <td>interior route in the local autonomous system</td> </tr> <tr> <td><b>RT_SCOPE_LINK</b></td> <td>route on this link</td> </tr> <tr> <td><b>RT_SCOPE_HOST</b></td> <td>route on the local host</td> </tr> <tr> <td><b>RT_SCOPE_NOWHERE</b></td> <td>destination doesn't exist</td> </tr> </table> </dd> 
 
<dd>The values between <b>RT_SCOPE_UNIVERSE</b> and <b>RT_SCOPE_SITE</b> are available to the user.</dd> 
 
<dd>The <i>rtm_flags</i> have the following meanings: <table> <tr> <td><b>RTM_F_NOTIFY</b></td> <td>if the route changes, notify the user via rtnetlink</td> </tr> <tr> <td><b>RTM_F_CLONED</b></td> <td>route is cloned from another route</td> </tr> <tr> <td><b>RTM_F_EQUALIZE</b></td> <td>a multipath equalizer (not yet implemented)</td> </tr> </table> </dd> 
 
<dd><i>rtm_table</i> specifies the routing table <table> <tr> <td><b>RT_TABLE_UNSPEC</b></td> <td>an unspecified routing table</td> </tr> <tr> <td><b>RT_TABLE_DEFAULT</b></td> <td>the default table</td> </tr> <tr> <td><b>RT_TABLE_MAIN</b></td> <td>the main table</td> </tr> <tr> <td><b>RT_TABLE_LOCAL</b></td> <td>the local table</td> </tr> </table> </dd> 
 
<dd>The user may assign arbitrary values between <b>RT_TABLE_UNSPEC</b> and <b>RT_TABLE_DEFAULT</b>. <table> <tr> <td colspan="3" style="text-align: center;">Attributes</td> </tr> <tr style="border-bottom-style: solid;"> <td><b>rta_type</b></td> <td>Value type</td> <td>Description</td> </tr> <tr> <td><b>RTA_UNSPEC</b></td> <td>-</td> <td>ignored</td> </tr> <tr> <td><b>RTA_DST</b></td> <td>protocol address</td> <td>Route destination address</td> </tr> <tr> <td><b>RTA_SRC</b></td> <td>protocol address</td> <td>Route source address</td> </tr> <tr> <td><b>RTA_IIF</b></td> <td>int</td> <td>Input interface index</td> </tr> <tr> <td><b>RTA_OIF</b></td> <td>int</td> <td>Output interface index</td> </tr> <tr> <td><b>RTA_GATEWAY</b></td> <td>protocol address</td> <td>The gateway of the route</td> </tr> <tr> <td><b>RTA_PRIORITY</b></td> <td>int</td> <td>Priority of route</td> </tr> <tr> <td><b>RTA_PREFSRC</b></td> <td>protocol address</td> <td>Preferred source address</td> </tr> <tr> <td><b>RTA_METRICS</b></td> <td></td> <td>Route metrics (see below).</td> </tr> <tr> <td><b>RTA_MULTIPATH</b></td> <td></td> <td>Multipath nexthop data (see below).</td> </tr> <tr> <td><b>RTA_PROTOINFO</b></td> <td></td> <td>No longer used</td> </tr> <tr> <td><b>RTA_FLOW</b></td> <td>int</td> <td>Route realm</td> </tr> <tr> <td><b>RTA_CACHEINFO</b></td> <td>struct rta_cacheinfo</td> <td>(see linux/rtnetlink.h)</td> </tr> <tr> <td><b>RTA_SESSION</b></td> <td></td> <td>No longer used</td> </tr> <tr> <td><b>RTA_MP_ALGO</b></td> <td></td> <td>No longer used</td> </tr> <tr> <td><b>RTA_TABLE</b></td> <td>int</td> <td>Routing table ID; if set, rtm_table is ignored</td> </tr> <tr> <td><b>RTA_MARK</b></td> <td>int</td> </tr> <tr> <td><b>RTA_MFC_STATS</b></td> <td>struct rta_mfc_stats</td> <td>(see linux/rtnetlink.h)</td> </tr> <tr> <td><b>RTA_VIA</b></td> <td>struct rtvia</td> <td>Gateway in different AF (see below)</td> </tr> <tr> <td><b>RTA_NEWDST</b></td> <td>protocol address</td> <td>Change packet destination address</td> </tr> <tr> <td><b>RTA_PREF</b></td> <td>char</td> <td>RFC4191 IPv6 router preference (see below)</td> </tr> <tr> <td><b>RTA_ENCAP_TYPE</b></td> <td>short</td> <td>Encapsulation type for lwtunnels (see below)</td> </tr> <tr> <td><b>RTA_ENCAP</b></td> <td></td> <td>Defined by RTA_ENCAP_TYPE</td> </tr> <tr> <td><b>RTA_EXPIRES</b></td> <td>int</td> <td>Expire time for IPv6 routes (in seconds)</td> </tr> </table> </dd> 
 
<dd><b>RTA_METRICS</b> contains an array of <i>struct rtattr</i> with their corresponding attributes:</dd><dd> <table> <tr> <td colspan="3" style="text-align: center;">Attributes</td> </tr> <tr style="border-bottom-style: solid;"> <td><b>rta_type</b></td> <td>Value type</td> <td>Description</td> </tr> <tr> <td><b>RTAX_UNSPEC</b></td> <td>-</td> <td>unspecified</td> </tr> <tr> <td><b>RTAX_LOCK</b></td> <td>__u32</td> <td>Bit field indicating which RTAX_* attributes are locked.</td> </tr> <tr> <td><b>RTAX_MTU</b></td> <td>__u32</td> <td>Maximum Transmission Unit for this route.</td> </tr> <tr> <td><b>RTAX_WINDOW</b></td> <td>__u32</td> <td>Maximum size of the receive window for this route.</td> </tr> <tr> <td><b>RTAX_RTT</b></td> <td>__u32</td> <td>Estimated round-trip time for this route.</td> </tr> <tr> <td><b>RTAX_RTTVAR</b></td> <td>__u32</td> <td>Estimated round-trip time variation for this route.</td> </tr> <tr> <td><b>RTAX_SSTHRESH</b></td> <td>__u32</td> <td>Slow start threshold to use for this route.</td> </tr> <tr> <td><b>RTAX_CWND</b></td> <td>__u32</td> <td>Maximum size of the congestion window for this route.</td> </tr> <tr> <td><b>RTAX_ADVMSS</b></td> <td>__u32</td> <td>Maximum Segment Size to advertise for this route.</td> </tr> <tr> <td><b>RTAX_REORDERING</b></td> <td>__u32</td> <td>Initial reordering level of packets for this route.</td> </tr> <tr> <td><b>RTAX_HOPLIMIT</b></td> <td>__u32</td> <td>Hop limit (TTL) to use for this route.</td> </tr> <tr> <td><b>RTAX_INITCWND</b></td> <td>__u32</td> <td>Initial congestion window to use for this route.</td> </tr> <tr> <td><b>RTAX_FEATURES</b></td> <td>__u32</td> <td>Features to enable for this route specifically.</td> </tr> <tr> <td><b>RTAX_RTO_MIN</b></td> <td>__u32</td> <td>Minimum Retransmission TimeOut to use for this route.</td> </tr> <tr> <td><b>RTAX_INITRWND</b></td> <td>__u32</td> <td>Initial size of the receive window for this route.</td> </tr> <tr> <td><b>RTAX_QUICKACK</b></td> <td>__u32</td> <td>Use quick ack for this route.</td> </tr> <tr> <td><b>RTAX_CC_ALGO</b></td> <td>asciiz string</td> <td>Congestion Control algorithm to use for this route.</td> </tr> <tr> <td><b>RTAX_FASTOPEN_NO_COOKIE</b></td> <td>__u32</td> <td>Allow TCP Fast Open without cookie.</td> </tr> </table> </dd>
<dd>Metrics that are locked with <b>RTAX_LOCK</b> take precedence over the values normally used by the kernel (computed or assigned by a sysctl or <a href="/docs/linux/man/2-setsockopt/">setsockopt</a>(2)). Therefore, some metrics, like <b>RTAX_RTO_MIN</b>, have no effect unless their bit is set in <b>RTAX_LOCK</b>.</dd> 
 
<dd><b>RTA_MULTIPATH</b> contains several packed instances of <i>struct rtnexthop</i> together with nested RTAs (<b>RTA_GATEWAY</b>):</dd> 
 
<dd><pre>struct rtnexthop {
    unsigned short rtnh_len;     /* Length of struct + length
                                    of RTAs */
    unsigned char  rtnh_flags;   /* Flags (see
                                    linux/rtnetlink.h) */
    unsigned char  rtnh_hops;    /* Nexthop priority */
    int            rtnh_ifindex; /* Interface index for this
                                    nexthop */
}
    </pre> </dd> 
 
<dd>There exist a bunch of <b>RTNH_*</b> macros similar to <b>RTA_*</b> and <b>NLHDR_*</b> macros useful to handle these structures.</dd> 
 
<dd><pre>struct rtvia {
    unsigned short rtvia_family;
    unsigned char  rtvia_addr[0];
};
    </pre> </dd> 
 
<dd><i>rtvia_addr</i> is the address, <i>rtvia_family</i> is its family type.</dd> 
 
<dd><b>RTA_PREF</b> may contain values <b>ICMPV6_ROUTER_PREF_LOW</b>, <b>ICMPV6_ROUTER_PREF_MEDIUM</b>, and <b>ICMPV6_ROUTER_PREF_HIGH</b> defined incw <i>&lt;linux/icmpv6.h&gt;</i>.</dd> 
 
<dd><b>RTA_ENCAP_TYPE</b> may contain values <b>LWTUNNEL_ENCAP_MPLS</b>, <b>LWTUNNEL_ENCAP_IP</b>, <b>LWTUNNEL_ENCAP_ILA</b>, or <b>LWTUNNEL_ENCAP_IP6</b> defined in <i>&lt;linux/lwtunnel.h&gt;</i>.</dd> 
 
<dd><b>Fill these values in!</b></dd></dl>
<dl> 
<dt><b>RTM_NEWNEIGH</b></dt> 
 
<dt><b>RTM_DELNEIGH</b></dt> 
 
<dt><b>RTM_GETNEIGH</b></dt> 
<dd>Add, remove, or receive information about a neighbor table entry (e.g., an ARP entry). The message contains an <i>ndmsg</i> structure.</dd>
<dd> <pre>struct ndmsg {
    unsigned char ndm_family;
    int           ndm_ifindex;  /* Interface index */
    __u16         ndm_state;    /* State */
    __u8          ndm_flags;    /* Flags */
    __u8          ndm_type;
};
struct nda_cacheinfo {
    __u32         ndm_confirmed;
    __u32         ndm_used;
    __u32         ndm_updated;
    __u32         ndm_refcnt;
};
    </pre> </dd> 
 
<dd><i>ndm_state</i> is a bit mask of the following states: <table> <tr> <td><b>NUD_INCOMPLETE</b></td> <td>a currently resolving cache entry</td> </tr> <tr> <td><b>NUD_REACHABLE</b></td> <td>a confirmed working cache entry</td> </tr> <tr> <td><b>NUD_STALE</b></td> <td>an expired cache entry</td> </tr> <tr> <td><b>NUD_DELAY</b></td> <td>an entry waiting for a timer</td> </tr> <tr> <td><b>NUD_PROBE</b></td> <td>a cache entry that is currently reprobed</td> </tr> <tr> <td><b>NUD_FAILED</b></td> <td>an invalid cache entry</td> </tr> <tr> <td><b>NUD_NOARP</b></td> <td>a device with no destination cache</td> </tr> <tr> <td><b>NUD_PERMANENT</b></td> <td>a static entry</td> </tr> </table> </dd> 
 
<dd>Valid <i>ndm_flags</i> are: <table> <tr> <td><b>NTF_PROXY</b></td> <td>a proxy arp entry</td> </tr> <tr> <td><b>NTF_ROUTER</b></td> <td>an IPv6 router</td> </tr> </table> </dd> 
 
<dd>The <i>rtattr</i> struct has the following meanings for the <i>rta_type</i> field: <table> <tr> <td><b>NDA_UNSPEC</b></td> <td>unknown type</td> </tr> <tr> <td><b>NDA_DST</b></td> <td>a neighbor cache n/w layer destination address</td> </tr> <tr> <td><b>NDA_LLADDR</b></td> <td>a neighbor cache link layer address</td> </tr> <tr> <td><b>NDA_CACHEINFO</b></td> <td>cache statistics</td> </tr> </table> </dd> 
 
<dd>If the <i>rta_type</i> field is <b>NDA_CACHEINFO</b>, then a <i>struct nda_cacheinfo</i> header follows.</dd></dl>
<dl> 
<dt><b>RTM_NEWRULE</b></dt> 
 
<dt><b>RTM_DELRULE</b></dt> 
 
<dt><b>RTM_GETRULE</b></dt> 
<dd>Add, delete, or retrieve a routing rule. Carries a <i>struct rtmsg</i></dd> 
<dt><b>RTM_NEWQDISC</b></dt> 
 
<dt><b>RTM_DELQDISC</b></dt> 
 
<dt><b>RTM_GETQDISC</b></dt> 
<dd>Add, remove, or get a queueing discipline. The message contains a <i>struct tcmsg</i> and may be followed by a series of attributes.</dd>
<dd> <pre>struct tcmsg {
    unsigned char    tcm_family;
    int              tcm_ifindex;   /* interface index */
    __u32            tcm_handle;    /* Qdisc handle */
    __u32            tcm_parent;    /* Parent qdisc */
    __u32            tcm_info;
};
    </pre> <table> <tr> <td colspan="3" style="text-align: center;">Attributes</td> </tr> <tr style="border-bottom-style: solid;"> <td><b>rta_type</b></td> <td>Value type</td> <td>Description</td> </tr> <tr> <td><b>TCA_UNSPEC</b></td> <td>-</td> <td>unspecified</td> </tr> <tr> <td><b>TCA_KIND</b></td> <td>asciiz string</td> <td>Name of queueing discipline</td> </tr> <tr> <td><b>TCA_OPTIONS</b></td> <td>byte sequence</td> <td>Qdisc-specific options follow</td> </tr> <tr> <td><b>TCA_STATS</b></td> <td>struct tc_stats</td> <td>Qdisc statistics</td> </tr> <tr> <td><b>TCA_XSTATS</b></td> <td>qdisc-specific</td> <td>Module-specific statistics</td> </tr> <tr> <td><b>TCA_RATE</b></td> <td>struct tc_estimator</td> <td>Rate limit</td> </tr> </table> </dd> 
 
<dd>In addition, various other qdisc-module-specific attributes are allowed. For more information see the appropriate include files.</dd></dl>
<dl> 
<dt><b>RTM_NEWTCLASS</b></dt> 
 
<dt><b>RTM_DELTCLASS</b></dt> 
 
<dt><b>RTM_GETTCLASS</b></dt> 
<dd>Add, remove, or get a traffic class. These messages contain a <i>struct tcmsg</i> as described above.</dd> 
<dt><b>RTM_NEWTFILTER</b></dt> 
 
<dt><b>RTM_DELTFILTER</b></dt> 
 
<dt><b>RTM_GETTFILTER</b></dt> 
<dd>Add, remove, or receive information about a traffic filter. These messages contain a <i>struct tcmsg</i> as described above.</dd>
</dl> <h2>VERSIONS</h2>
<p><b>rtnetlink</b> is a new feature of Linux 2.2.</p> <h2>BUGS</h2>
<p>This manual page is incomplete.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-cmsg/">cmsg</a></b>(3), <b><a href="/docs/linux/man/3-rtnetlink/">rtnetlink</a></b>(3), <b><a href="/docs/linux/man/7-ip/">ip</a></b>(7), <b><a href="/docs/linux/man/7-netlink/">netlink</a></b>(7)</p>
