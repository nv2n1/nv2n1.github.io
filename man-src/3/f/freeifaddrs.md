---

title: "freeifaddrs(3)"
name: "freeifaddrs"
section: "3"
letter: "f"
url: "/docs/linux/man/3-freeifaddrs/"
description: "getifaddrs, freeifaddrs – get interface addresses"
---

<p>getifaddrs, freeifaddrs – get interface addresses</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/types.h&gt;
#include &lt;ifaddrs.h&gt;
int getifaddrs(struct ifaddrs **ifap);
void freeifaddrs(struct ifaddrs *ifa);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>getifaddrs</b>() function creates a linked list of structures describing the network interfaces of the local system, and stores the address of the first item of the list in <i>*ifap</i>. The list consists of <i>ifaddrs</i> structures, defined as follows:</p>

<pre>struct ifaddrs {
    struct ifaddrs  *ifa_next;    /* Next item in list */
    char            *ifa_name;    /* Name of interface */
    unsigned int     ifa_flags;   /* Flags from SIOCGIFFLAGS */
    struct sockaddr *ifa_addr;    /* Address of interface */
    struct sockaddr *ifa_netmask; /* Netmask of interface */
    union {
        struct sockaddr *ifu_broadaddr;
                         /* Broadcast address of interface */
        struct sockaddr *ifu_dstaddr;
                         /* Point-to-point destination address */
    } ifa_ifu;
#define              ifa_broadaddr ifa_ifu.ifu_broadaddr
#define              ifa_dstaddr   ifa_ifu.ifu_dstaddr
    void            *ifa_data;    /* Address-specific data */
};
</pre><p>The <i>ifa_next</i> field contains a pointer to the next structure on the list, or NULL if this is the last item of the list.</p>
<p>The <i>ifa_name</i> points to the null-terminated interface name.</p>
<p>The <i>ifa_flags</i> field contains the interface flags, as returned by the <b>SIOCGIFFLAGS</b> <b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2) operation (see <b><a href="/docs/linux/man/7-netdevice/">netdevice</a></b>(7) for a list of these flags).</p>
<p>The <i>ifa_addr</i> field points to a structure containing the interface address. (The <i>sa_family</i> subfield should be consulted to determine the format of the address structure.) This field may contain a null pointer.</p>
<p>The <i>ifa_netmask</i> field points to a structure containing the netmask associated with <i>ifa_addr</i>, if applicable for the address family. This field may contain a null pointer.</p>
<p>Depending on whether the bit <b>IFF_BROADCAST</b> or <b>IFF_POINTOPOINT</b> is set in <i>ifa_flags</i> (only one can be set at a time), either <i>ifa_broadaddr</i> will contain the broadcast address associated with <i>ifa_addr</i> (if applicable for the address family) or <i>ifa_dstaddr</i> will contain the destination address of the point-to-point interface.</p>
<p>The <i>ifa_data</i> field points to a buffer containing address-family-specific data; this field may be NULL if there is no such data for this interface.</p>
<p>The data returned by <b>getifaddrs</b>() is dynamically allocated and should be freed using <b>freeifaddrs</b>() when no longer needed.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>getifaddrs</b>() returns zero; on error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<p><b>getifaddrs</b>() may fail and set <i>errno</i> for any of the errors specified for <b><a href="/docs/linux/man/2-socket/">socket</a></b>(2), <b><a href="/docs/linux/man/2-bind/">bind</a></b>(2), <b><a href="/docs/linux/man/2-getsockname/">getsockname</a></b>(2), <b><a href="/docs/linux/man/2-recvmsg/">recvmsg</a></b>(2), <b><a href="/docs/linux/man/2-sendto/">sendto</a></b>(2), <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3), or <b><a href="/docs/linux/man/3-realloc/">realloc</a></b>(3).</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>getifaddrs (), freeifaddrs ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>None.</p> <h2>HISTORY</h2>
<p>This function first appeared in BSDi and is present on the BSD systems, but with slightly different semantics documented—returning one entry per interface, not per address. This means <i>ifa_addr</i> and other fields can actually be NULL if the interface has no address, and no link-level address is returned if the interface has an IP address assigned. Also, the way of choosing either <i>ifa_broadaddr</i> or <i>ifa_dstaddr</i> differs on various systems.</p>
<p><b>getifaddrs</b>() first appeared in glibc 2.3, but before glibc 2.3.3, the implementation supported only IPv4 addresses; IPv6 support was added in glibc 2.3.3. Support of address families other than IPv4 is available only on kernels that support netlink.</p> <h2>NOTES</h2>
<p>The addresses returned on Linux will usually be the IPv4 and IPv6 addresses assigned to the interface, but also one <b>AF_PACKET</b> address per interface containing lower-level details about the interface and its physical layer. In this case, the <i>ifa_data</i> field may contain a pointer to a <i>struct rtnl_link_stats</i>, defined in <i>&lt;linux/if_link.h&gt;</i> (in Linux 2.4 and earlier, <i>struct net_device_stats</i>, defined in <i>&lt;linux/netdevice.h&gt;</i>), which contains various interface attributes and statistics.</p> <h2>EXAMPLES</h2>
<p>The program below demonstrates the use of <b>getifaddrs</b>(), <b>freeifaddrs</b>(), and <b><a href="/docs/linux/man/3-getnameinfo/">getnameinfo</a></b>(3). Here is what we see when running this program on one system:</p>

<pre>$<b> ./a.out</b>;
lo       AF_PACKET (17)
                tx_packets =        524; rx_packets =        524
                tx_bytes   =      38788; rx_bytes   =      38788
wlp3s0   AF_PACKET (17)
                tx_packets =     108391; rx_packets =     130245
                tx_bytes   =   30420659; rx_bytes   =   94230014
em1      AF_PACKET (17)
                tx_packets =          0; rx_packets =          0
                tx_bytes   =          0; rx_bytes   =          0
lo       AF_INET (2)
                address: &lt;127.0.0.1&gt;
wlp3s0   AF_INET (2)
                address: &lt;192.168.235.137&gt;
lo       AF_INET6 (10)
                address: &lt;::1&gt;
wlp3s0   AF_INET6 (10)
                address: &lt;fe80::7ee9:d3ff:fef5:1a91%wlp3s0&gt;
</pre><h3>Program source</h3>

<pre>#define _GNU_SOURCE     /* To get defns of NI_MAXSERV and NI_MAXHOST */
#include &lt;arpa/inet.h&gt;
#include &lt;sys/socket.h&gt;
#include &lt;netdb.h&gt;
#include &lt;ifaddrs.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;unistd.h&gt;
#include &lt;linux/if_link.h&gt;
int main(int argc, char *argv[])
{
    struct ifaddrs *ifaddr;
    int family, s;
    char host[NI_MAXHOST];
    if (getifaddrs(&amp;ifaddr) == -1) {
        perror(&quot;getifaddrs&quot;);
        exit(EXIT_FAILURE);
    }
    /* Walk through linked list, maintaining head pointer so we
       can free list later.  */
    for (struct ifaddrs *ifa = ifaddr; ifa != NULL;
             ifa = ifa-&gt;ifa_next) {
        if (ifa-&gt;ifa_addr == NULL)
            continue;
        family = ifa-&gt;ifa_addr-&gt;sa_family;
        /* Display interface name and family (including symbolic
           form of the latter for the common families).  */
        printf(&quot;%-8s %s (%d)\n&quot;,
               ifa-&gt;ifa_name,
               (family == AF_PACKET) ? &quot;AF_PACKET&quot; :
               (family == AF_INET) ? &quot;AF_INET&quot; :
               (family == AF_INET6) ? &quot;AF_INET6&quot; : &quot;???&quot;,
               family);
        /* For an AF_INET* interface address, display the address.  */
        if (family == AF_INET || family == AF_INET6) {
            s = getnameinfo(ifa-&gt;ifa_addr,
                    (family == AF_INET) ? sizeof(struct sockaddr_in) :
                                          sizeof(struct sockaddr_in6),
                    host, NI_MAXHOST,
                    NULL, 0, NI_NUMERICHOST);
            if (s != 0) {
                printf(&quot;getnameinfo() failed: %s\n&quot;, gai_strerror(s));
                exit(EXIT_FAILURE);
            }
            printf(&quot;\t\taddress: &lt;%s&gt;\n&quot;, host);
        } else if (family == AF_PACKET &amp;&amp; ifa-&gt;ifa_data != NULL) {
            struct rtnl_link_stats *stats = ifa-&gt;ifa_data;
            printf(&quot;\t\ttx_packets = %10u; rx_packets = %10u\n&quot;
                   &quot;\t\ttx_bytes   = %10u; rx_bytes   = %10u\n&quot;,
                   stats-&gt;tx_packets, stats-&gt;rx_packets,
                   stats-&gt;tx_bytes, stats-&gt;rx_bytes);
        }
    }
    freeifaddrs(ifaddr);
    exit(EXIT_SUCCESS);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-bind/">bind</a></b>(2), <b><a href="/docs/linux/man/2-getsockname/">getsockname</a></b>(2), <b><a href="/docs/linux/man/2-socket/">socket</a></b>(2), <b><a href="/docs/linux/man/7-packet/">packet</a></b>(7), <b><a href="/docs/linux/man/8-ifconfig/">ifconfig</a></b>(8)</p>
