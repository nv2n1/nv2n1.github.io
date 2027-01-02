---
title: "kdk_config_freeall(3)"
name: "kdk_config_freeall"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kdk_config_freeall/"
description: "kdk_config_freeall – 用于回收字符串列表"
---

<p>kdk_config_freeall – 用于回收字符串列表</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libkyconf.h&gt;</code></pre><h3>Functions</h3><h3>void kdk_config_freeall (char ** ptr) [inline]</h3><p>用于回收字符串列表</p><p>Parameters</p><p>ptr 字符串列表</p><p>Link with -lkyconf.</p><h2>Detailed Description</h2>
<p>接口的主要功能是用于回收字符串列表</p> <h2>EXAMPLES</h2>
<pre>#include &lt;libkyconf.h&gt;
#include &lt;stdio.h&gt;
#include &lt;string.h&gt;
int main()
{
    char **keylist = NULL;
    int id = kdk_conf_init(&quot;struct.conf&quot;);
    ASSERT_NOT_NULL(id, -1);
    char **grouplist = kdk_conf_list_group(id);
    ASSERT_NOT_NULL(grouplist, -1);
    char *tmpgroup;
    int index = 0;
    while ((tmpgroup = grouplist[index]))
    {
        printf(&quot;Group: %s0, tmpgroup);
        keylist = kdk_conf_list_key(id, tmpgroup);
        ASSERT_NOT_NULL(keylist, -1);
        char *tmpkey;
        int k_index = 0;
        while ((tmpkey = keylist[k_index]))
        {
            const char *tmpval = kdk_conf_get_value(id, tmpgroup, tmpkey);
            printf(&quot;%s = %s0, tmpkey , tmpval);
            k_index ++;
        }
        kdk_config_freeall(keylist);
        index ++;
    }
    kdk_conf_destroy(id);
    kdk_config_freeall(grouplist);
    return 0;
}
</pre> <h2>CONFORMING TO</h2>
<p>These functions are as per the withdrawn POSIX.1e draft specification. The following functions are Linux extensions: <b>kdk_conf_init</b>(), <b>kdk_conf_destroy</b>(), <b>kdk_conf_reload</b>(), <b>kdk_conf_get_value</b>(), <b>kdk_conf_list_key</b>() and <b>kdk_conf_list_group</b>().</p> <h2>SEE ALSO</h2>
<p><b>kdk_conf_init</b>(3), <b>kdk_conf_destroy</b>(3), <b>kdk_conf_reload</b>(3), <b>kdk_conf_get_value</b>(3), <b>kdk_conf_list_key</b>(3) and <b>kdk_conf_list_group</b>(3).</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libkyconf.h from the source code.</p>
