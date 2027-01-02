---
title: "nlinline_if_nametoindex(3)"
name: "nlinline_if_nametoindex"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nlinline_if_nametoindex/"
description: "nlinline_if_nametoindex – configure network interfaces"
---

<p>nlinline_if_nametoindex, nlinline_linksetupdown, nlinline_ipaddr_add, nlinline_ipaddr_del, nlinline_iproute_add, nlinline_iproute_del, nlinline_iplink_add, nlinline_iplink_del, nlinline_linksetaddr, nlinline_linkgetaddr - configure network interfaces</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nlinline.h&gt;
int nlinline_if_nametoindex(const char *ifname);
int nlinline_linksetupdown(unsigned int ifindex, int updown);
int nlinline_ipaddr_add(int family, void *addr, int prefixlen, unsigned int ifindex);
int nlinline_ipaddr_del(int family, void *addr, int prefixlen, unsigned int ifindex);
int nlinline_iproute_add(int family, void *dst_addr, int dst_prefixlen, void *gw_addr, unsigned int ifindex);
int nlinline_iproute_del(int family, void *dst_addr, int dst_prefixlen, void *gw_addr, unsigned int ifindex);
int nlinline_iplink_add(const char *ifname, unsigned int ifindex, const char *type, const char *data);
int nlinline_iplink_del(const char *ifname, unsigned int ifindex);
int nlinline_linksetaddr(unsigned int ifindex, void *macaddr);
int nlinline_linkgetaddr(unsigned int ifindex, void *macaddr);
int nlinline_linksetmtu(unsigned int ifindex, unsigned int mtu);</code></pre><h2>DESCRIPTION</h2>
<p>NLINLINE (netlink inline) is a <i>library</i> of inline functions providing C programmers with very handy functions to configure network stacks. NLINLINE is entirely implemented in a header file, nlinline.h.</p>
<dl> 
<dt><b>nlinline_if_nametoindex</b></dt> 
<dd>This function returns the index of the network interface whose name is <i>ifname</i>.</dd> 
<dt><b>nlinline_linksetupdown</b></dt> 
<dd>This function turns the interface <i>ifindex</i> up (<i>updown</i> == <b>1</b>) or down (<i>updown</i> == <b>0</b>).</dd> 
<dt><b>nlinline_ipaddr_add</b></dt> 
<dd>This function adds an IP address to the interface <i>ifindex</i>. It supports IPv4 (<i>family</i> == <b>AF_INET</b>) and IPv6 (<i>family</i> == <b>AF_INET6</b>).</dd> 
<dt><b>nlinline_ipaddr_del</b></dt> 
<dd>This function removes the IP address from the interface <i>ifindex</i>. It supports IPv4 (<i>family</i> == <b>AF_INET</b>) and IPv6 (<i>family</i> == <b>AF_INET6</b>).</dd> 
<dt><b>nlinline_iproute_add</b></dt> 
<dd>This function adds a static route to <i>dst_addr</i>/<i>dst_prefixlen</i> network through the gateway <i>gw_addr</i>. If <i>dst_addr</i> == <b>NULL</b> it adds a default route. <i>ifindex</i> must be specified when <i>gw_addr</i> is an IPv6 link local address.</dd> 
<dt><b>nlinline_iproute_del</b></dt> 
<dd>This function removes the static route to <i>dst_addr</i>/<i>dst_prefixlen</i> network through the gateway <i>gw_addr</i>.</dd> 
<dt><b>nlinline_iplink_add</b></dt> 
<dd>This function adds a new link of type <i>type</i>, named <i>ifname</i>. The value of <i>data</i> depends on the type of link and can be NULL. A default interface name is assigned if <i>name</i> == <b>NULL</b>. The link is created with a given index when <i>ifindex</i> is positive.</dd> 
<dt><b>nlinline_iplink_del</b></dt> 
<dd>This function removes a link. The link to be deleted can be identified by its name (<i>ifname</i>) or by its index (<i>ifindex</i>). Either <i>ifindex</i> can be zero or <i>ifname</i> can be <b>NULL</b>. It is possible to use both <i>ifindex</i> and <i>ifname</i> to identify the link. An error may occur if the parameters are inconsistent.</dd> 
<dt><b>nlinline_linksetaddr</b></dt> 
<dd>This functions sets the mac address of the interface <i>ifindex</i>.</dd> 
<dt><b>nlinline_linkgetaddr</b></dt> 
<dd>This functions gets the mac address of the interface <i>ifindex</i>.</dd> 
<dt><b>nlinline_linksetmtu</b></dt> 
<dd>This functions sets the MTU (Maximum Transfer Unit) of the interface <i>ifindex</i>.</dd>
</dl>
<p>IP addresses are <b>void *</b> arguments, any sequence of 4 or 16 bytes (in network byte order) is a legal IPv4 or IPv6 address respectively.</p>
<p><b>nlinline</b> functions do not add dependencies at run-time. This is useful for security critical applications (like PAM modules) These inline functions use netlink only, they do not depend on the obsolete netdevice (ioctl) API. Only the code of referenced inline functions enters in the object and executable code.</p> <h2>RETURN VALUE</h2>
<p><b>nlinline_if_nametoindex</b> returns the interface index or -1 if an error occurred (in which case, errno is set appropriately)</p>
<p>All the other functions return zero in case of success. On error, -1 is returned, and errno is set appropriately.</p>
<p>(<b>nlinline_iplink_add</b> can return the (positive) ifindex of the newly created link when the argument <i>ifindex</i> is -1 and the stack supports this feature.)</p> <h2>EXAMPLE</h2>
<pre>#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;stdint.h&gt;
#include &lt;nlinline.h&gt;
int main(int argc, char *argv[]) {
  uint8_t ipv4addr[] = {192,168,2,2};
  uint8_t ipv4gw[] = {192,168,2,1};
  uint8_t ipv6addr[16] = {0x20, 0x01, 0x07, 0x60, [15] = 0x02};
  uint8_t ipv6gw[16] = {0x20, 0x01, 0x07, 0x60, [15] = 0x01};
  int ifindex = nlinline_if_nametoindex(argv[1]);
  if (ifindex &gt; 0)
    printf(&quot;%d\n&quot;, ifindex);
  else {
    perror(&quot;nametoindex&quot;);
    return 1;
  }
  if (nlinline_linksetupdown(ifindex, 1) &lt; 0)
    perror(&quot;link up&quot;);
  if (nlinline_ipaddr_add(AF_INET, ipv4addr, 24, ifindex) &lt; 0)
    perror(&quot;addr ipv4&quot;);
  if (nlinline_iproute_add(AF_INET, NULL, 0, ipv4gw, 0) &lt; 0)
    perror(&quot;addr ipv6&quot;);
  if (nlinline_ipaddr_add(AF_INET6, ipv6addr, 64, ifindex) &lt; 0)
    perror(&quot;route ipv4&quot;);
  if (nlinline_iproute_add(AF_INET6, NULL, 0, ipv6gw, 0) &lt; 0)
    perror(&quot;route ipv6&quot;);
  return 0;
}</pre>
<p>This program takes the name of an interface from the command line. It turns that interface up and sets the interface IPv4 and IPv6 addresses and default routes.</p> <h2>AUTHOR</h2>
<p>VirtualSquare. Project leader: Renzo Davoli</p>
