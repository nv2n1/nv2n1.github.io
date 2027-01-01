---
title: "libkynetinfo(3)"
name: "libkynetinfo"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libkynetinfo/"
description: "libkynetinfo – 获取网络信息"
---

<p>kdk_net_get_port_stat, kdk_net_get_multiple_port_stat, kdk_net_get_route, kdk_net_free_route, kdk_net_get_iptable_rules, kdk_net_free_chain, kdk_net_get_netmask, kdk_net_get_proc_port, kdk_net_get_up_port, kdk_net_get_hosts, kdk_net_get_hosts_domain, kdk_net_get_resolv_conf, kdk_net_freeal - 获取网络信息</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libkynetinfo.h&gt;
extern int kdk_net_get_port_stat(int port);
extern int kdk_net_get_multiple_port_stat(int start, int end, int *result);
extern prouteMapList kdk_net_get_route();
extern void kdk_net_free_route(prouteMapList list);
extern pChain kdk_net_get_iptable_rules();
extern void kdk_net_free_chain(pChain list);
extern void kdk_net_get_netmask(IN const char *nc, OUT char *mask);
extern char **kdk_net_get_proc_port();
extern char **kdk_net_get_up_port();
extern char* kdk_net_get_hosts();
extern char* kdk_net_get_hosts_domain();
extern char** kdk_net_get_resolv_conf();
extern inline void kdk_net_freeall(char **ptr);
Link with -lkynetinfo.</code></pre><h2>Detailed Description</h2>
<p>This library contains network information.</p> <h2>DATA STRUCTURES</h2>
<p>Structure <b>route</b> contains information related to a Firewall:</p>
<p><b>typedef struct route {</b> <br/> char name[32]; //网卡名 <br/> char addr[16]; //网关地址 <br/> struct route *next; <br/> } routeMapList, *prouteMapList;<b></b></p>
<p>There are other members not documented here, which are only meant for libkynetinfo internal use.</p>
<p>Structure <b>chain</b> contains information related to a Gateway:</p>
<p><b>typedef struct chain {</b> <br/> char total[16]; //链名 <br/> char policy[32]; //链的规则 <br/> pChainData data; <br/> struct chain *next; <br/> } Chain, *pChain;<b></b></p>
<p>There are other members not documented here, which are only meant for libkynetinfo internal use.</p>
<p>Structure <b>chain_data</b> contains information related to a Gateway specific information:</p>
<p><b>typedef struct chain_data {</b> <br/> char target[8]; <br/> char prot[4 + 1]; <br/> char opt[4 + 1]; <br/> char source[32]; <br/> char destination[64]; <br/> char option[128]; <br/> struct chain_data *next; <br/> } chainData, *pChainData;<b></b></p>
<p>There are other members not documented here, which are only meant for libkynetinfo internal use.</p> <h2>RETURN VALUE</h2>
<p>The return value is generally specific to the individual function called.</p> <h2>CONFORMING TO</h2>
<p>These functions are as per the withdrawn POSIX.1e draft specification. The following functions are Linux extensions: <b>kdk_net_get_multiple_port_stat</b>(), <b>kdk_net_get_port_stat</b>(), <b>kdk_net_get_route</b>(), <b>kdk_net_get_iptable_rules</b>(), <b>kdk_net_free_route</b>(), <b>kdk_net_get_netmask</b>(), <b>kdk_net_free_chain</b>(), <b>kdk_net_get_up_port</b>(), <b>kdk_net_get_hosts</b>(), <b>kdk_net_get_hosts_domain</b>(), <b>kdk_net_freeall</b>(), <b>kdk_net_get_proc_port</b>() and <b>kdk_net_get_resolv_conf</b>().</p> <h2>SEE ALSO</h2>
<p><b>kdk_net_get_multiple_port_stat</b>(3), <b>kdk_net_get_port_stat</b>(3), <b>kdk_net_get_route</b>(3), <b>kdk_net_get_iptable_rules</b>(3), <b>kdk_net_free_route</b>(3), <b>kdk_net_get_netmask</b>(3), <b>kdk_net_free_chain</b>(3), <b>kdk_net_get_up_port</b>(3), <b>kdk_net_get_hosts</b>(3), <b>kdk_net_get_hosts_domain</b>(3), <b>kdk_net_freeall</b>(3), <b>kdk_net_get_proc_port</b>(3) and <b>kdk_net_get_resolv_conf</b>(3).</p>
