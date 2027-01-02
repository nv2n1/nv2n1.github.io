---
title: "kdk_conf_list_group(3)"
name: "kdk_conf_list_group"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kdk_conf_list_group/"
description: "kdk_conf_list_group – 列举id对应配置文件的所有Group"
---

<p>kdk_conf_list_group – 列举id对应配置文件的所有Group</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libkyconf.h&gt;</code></pre><h3>Functions</h3><h3>char** const kdk_conf_list_group (int id)</h3><p>列举id对应配置文件的所有Group，结尾以NULL指针表示</p><p>Parameters</p><p>id 由kdk_conf_init返回的句柄值</p><p>Returns</p><p>const char** const 以NULL结尾的字符串列表</p><p>Link with -lkyconf.</p><h2>Detailed Description</h2>
<p>接口的主要功能是列举id对应配置文件的所有Group</p> <h2>EXAMPLES</h2>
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
<p>These functions are as per the withdrawn POSIX.1e draft specification. The following functions are Linux extensions: <b>kdk_conf_init</b>(), <b>kdk_conf_destroy</b>(), <b>kdk_conf_reload</b>(), <b>kdk_conf_get_value</b>(), <b>kdk_conf_list_key</b>() and <b>kdk_config_freeall</b>().</p> <h2>SEE ALSO</h2>
<p><b>kdk_conf_init</b>(3), <b>kdk_conf_destroy</b>(3), <b>kdk_conf_reload</b>(3), <b>kdk_conf_get_value</b>(3), <b>kdk_conf_list_key</b>(3) and <b>kdk_config_freeall</b>(3).</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libkyconf.h from the source code.</p>
