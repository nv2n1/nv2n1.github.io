---
title: "kdk_nc_freeall(3)"
name: "kdk_nc_freeall"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kdk_nc_freeall/"
description: "kdk_nc_freeall – 用于回收字符串列表"
---

<p>kdk_nc_freeall – 用于回收字符串列表</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libkync.h&gt;
extern inline void kdk_nc_freeall(char **ptr);
Link with -lkyhw.</code></pre><h2>Detailed Description</h2>
<p>The main function of the interface is to recycle a list of strings of type char **.</p>
<p>The argument <i>ptr</i> is a list of strings of type char **.</p> <h2>RETURN VALUE</h2>
<p>No return value</p> <h2>EXAMPLES</h2>
<pre>#include &quot;libkync.h&quot;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
int main()
{
    char **cards = kdk_nc_get_cardlist();
    size_t index = 0;
    printf(&quot;所有网卡：\n&quot;);
    while (cards[index])
    {
        char *mac = kdk_nc_get_phymac(cards[index]);
        char *ipv4 = kdk_nc_get_private_ipv4(cards[index]);
        char *ipv6 = kdk_nc_get_private_ipv6(cards[index]);
        char *driver = kdk_nc_get_driver(cards[index]);
        char vendor[256] = &quot; &quot;, product[256] = &quot; &quot;;
        kdk_nc_get_vendor_and_product(cards[index], vendor, product);
        printf(&quot;Card %zd: %sStatus: %sMac: %sIPv4: %sIPv6: %s Vendor: %s Product: %s Type: %s driver: %s\n&quot;,
               index + 1, cards[index], kdk_nc_is_up(cards[index]) == 1 ? &quot;Up&quot; : &quot;Down&quot;,
               mac, ipv4, ipv6, vendor, product,
               kdk_nc_is_wireless(cards[index]) ? &quot;wireless&quot; : &quot;ethernet&quot;, driver);
        char **list4 = kdk_nc_get_ipv4(cards[index]);
        int i = 0;
        printf(&quot;AllIpV4: &quot;);
        while (list4 &amp;&amp; list4[i])
        {
            printf(&quot;%s&quot;, list4[i++]);
        }
        printf(&quot;\n&quot;);
        char **list6 = kdk_nc_get_ipv6(cards[index]);
        printf(&quot;AllIpV6: &quot;);
        i = 0;
        while (list6 &amp;&amp; list6[i])
        {
            printf(&quot;%s&quot;, list6[i++]);
        }
        printf(&quot;\n&quot;);
        free(mac);
        free(ipv4);
        free(ipv6);
        free(list4);
        free(list6);
        free(driver);
        index++;
    }
    kdk_nc_freeall(cards);
    char **upcards = kdk_nc_get_upcards();
    index = 0;
    printf(&quot;工作网卡：\n&quot;);
    while (upcards[index])
    {
        printf(&quot;Card %zd: %s\n&quot;, index + 1, upcards[index]);
        index++;
    }
    kdk_nc_freeall(upcards);
    return 0;
} 
</pre> <h2>CONFORMING TO</h2>
<p>These functions are as per the withdrawn POSIX.1e draft specification. The following functions are Linux extensions: <b>kdk_nc_is_up</b>(), <b>kdk_nc_get_upcards</b>(), <b>kdk_nc_get_cardlist</b>(), <b>kdk_nc_get_private_ipv4</b>(), <b>kdk_nc_get_ipv4</b>(), <b>kdk_nc_get_private_ipv6</b>(), <b>kdk_nc_get_ipv6</b>(), <b>kdk_nc_is_wireless</b>(), <b>kdk_nc_get_vendor_and_product</b>(), <b>kdk_nc_get_phymac</b>(), and <b>kdk_nc_get_driver</b>().</p> <h2>SEE ALSO</h2>
<p><b>kdk_nc_is_up</b>(3), <b>kdk_nc_get_upcards</b>(3), <b>kdk_nc_get_cardlist</b>(3), <b>kdk_nc_get_private_ipv4</b>(3), <b>kdk_nc_get_ipv4</b>(3), <b>kdk_nc_get_private_ipv6</b>(3), <b>kdk_nc_get_ipv6</b>(3), <b>kdk_nc_is_wireless</b>(3), <b>kdk_nc_get_vendor_and_product</b>(3), <b>kdk_nc_get_phymac</b>(3), and <b>kdk_nc_get_driver</b>(3).</p>
