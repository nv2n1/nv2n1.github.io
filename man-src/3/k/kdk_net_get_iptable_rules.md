---
title: "kdk_net_get_iptable_rules(3)"
name: "kdk_net_get_iptable_rules"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kdk_net_get_iptable_rules/"
description: "kdk_net_get_iptable_rules – 获取防火墙信息"
---

<p>kdk_net_get_iptable_rules – 获取防火墙信息</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libkynetinfo.h&gt;
extern pChain kdk_net_get_iptable_rules();
Link with -lkynetinfo.</code></pre><h2>Detailed Description</h2>
<p>The main function of the interface is to obtain firewall information.</p> <h2>RETURN VALUE</h2>
<p>On success, returns a pointer to a <i>pChain</i> structure containing firewall information.</p>
<p>The <i>pChain</i> structure is defined in <i>&lt;libkynetinfo.h&gt;</i> as follows:</p>
<p> <br/> typedef struct chain <br/> { <br/> char total[16]; //链名 <br/> char policy[32]; //链的规则 <br/> pChainData data; <br/> struct chain *next; <br/> } Chain, *pChain;</p>
<p> <br/> typedef struct chain_data <br/> { <br/> char target[8]; <br/> char prot[4 + 1]; <br/> char opt[4 + 1]; <br/> char source[32]; <br/> char destination[64]; <br/> char option[128]; <br/> struct chain_data *next; <br/> } chainData, *pChainData;</p>
<p>On error, return <b>NULL.</b></p> <h2>EXAMPLES</h2>
<pre>#include &quot;libkynetinfo.h&quot;
#include &quot;stdio.h&quot;
#include &quot;stdlib.h&quot;
int main(int argc, char *argv[])
{
    prouteMapList list = kdk_net_get_route(), tmp = list;
    while (tmp)
    {
        printf(&quot;%s default route %s0, tmp-&gt;name, tmp-&gt;addr);
        tmp = tmp-&gt;next;
    }
    kdk_net_free_route(list);
    if (argc &lt; 2)
        printf(&quot;please input test port num0);
    else
        printf(&quot;port:%s's state %d0, argv[1], kdk_net_get_port_stat(atoi(argv[1])));
    
    pChain chain = kdk_net_get_iptable_rules();
    pChain tmpchain = chain;
    while(tmpchain)
    {
        printf(&quot;Chain: %spolice: %s0,tmpchain-&gt;total,tmpchain-&gt;policy);
        pChainData tmpData = tmpchain-&gt;data;
        if(tmpData)
            printf(&quot;target: %sprot: %sopt: %ssource: %sdestination: %soption: %s0,tmpData-&gt;target,tmpData-&gt;prot,tmpData-&gt;opt,
                                tmpData-&gt;source,tmpData-&gt;destination,tmpData-&gt;option);
        printf(&quot;0);
        tmpchain = tmpchain-&gt;next;
    }
    kdk_net_free_chain(chain);
    int result[65536];
    int net = kdk_net_get_multiple_port_stat(0, 1000, result);
    if(net == 0)
    {
        size_t count = 0;
        for(;count &lt; 1000 ;count++)
        {
            printf(&quot;%d&quot;, result[count]);
        }
    }
    else
        printf(&quot;Failed With %d&quot;, net);
     printf(&quot;0);
    
    char mask[32] = &quot; &quot;;
    kdk_net_get_netmask(&quot;enaftgm1i0&quot;, mask);
    printf(&quot;mask = %s0, mask);
    char **port = kdk_net_get_proc_port();
    size_t index = 0;
    while(port[index])
    {
        printf(&quot;No.%ld, port = %s0, index+1, port[index]);
        index++;
    }
    kdk_net_freeall(port);
    port = kdk_net_get_up_port();
    index = 0;
    while(port[index])
    {
        printf(&quot;No.%ld, port = %s0, index+1, port[index]);
        index++;
    }
    kdk_net_freeall(port);
    char *hosts = kdk_net_get_hosts();
    if (hosts != NULL)
    {
        printf(&quot;hosts = %s0, hosts);
        free(hosts);
    }
    char *domain = kdk_net_get_hosts_domain();
    if (domain != NULL)
    {
        printf(&quot;domain = %s0, domain);
        free(domain);
    }
    char **resolv = kdk_net_get_resolv_conf();
    index = 0;
    while(resolv[index])
    {
        printf(&quot;No.%ld, resolv = %s0, index+1, resolv[index]);
        index++;
    }
    kdk_net_freeall(resolv);
    return 0;
}
</pre> <h2>CONFORMING TO</h2>
<p>These functions are as per the withdrawn POSIX.1e draft specification. The following functions are Linux extensions: <b>kdk_net_get_netmask</b>(), <b>kdk_net_get_port_stat</b>(), <b>kdk_net_get_multiple_port_stat</b>(), <b>kdk_net_get_route</b>(), <b>kdk_net_free_route</b>(), <b>kdk_net_free_chain</b>(), <b>kdk_net_get_proc_port</b>(), <b>kdk_net_get_up_port</b>(), <b>kdk_net_get_hosts</b>(), <b>kdk_net_get_hosts_domain</b>(), <b>kdk_net_get_resolv_conf</b>() and <b>kdk_net_freeall</b>().</p> <h2>SEE ALSO</h2>
<p><b>kdk_net_get_netmask</b>(3), <b>kdk_net_get_port_stat</b>(3), <b>kdk_net_get_multiple_port_stat</b>(3), <b>kdk_net_get_route</b>(3), <b>kdk_net_free_route</b>(3), <b>kdk_net_free_chain</b>(3), <b>kdk_net_get_up_port</b>(3), <b>kdk_net_get_hosts</b>(3), <b>kdk_net_get_hosts_domain</b>(3), <b>kdk_net_get_resolv_conf</b>(3) and <b>kdk_net_freeall</b>(3).</p>
