---
title: "kdk_package_get_packagelist(3)"
name: "kdk_package_get_packagelist"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kdk_package_get_packagelist/"
description: "kdk_package_get_packagelist – 获取系统中所有包列表"
---

<p>kdk_package_get_packagelist – 获取系统中所有包列表</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libkypackages.h&gt;
extern kdk_package_list* kdk_package_get_packagelist();
Link with -lkypackage.</code></pre><h2>Detailed Description</h2>
<p>The main function of the interface is to obtain a list of all packages in the system.</p> <h2>RETURN VALUE</h2>
<p>On success, returns a pointer to a <i>kdk_package_list</i> structure containing gateway information.</p>
<p>The <i>kdk_package_list</i> structure is defined in <i>&lt;libkypackages.h&gt;</i> as follows:</p>
<p> <br/> typedef struct { <br/> unsigned int nums; <br/> kdk_package_t **list; <br/> }kdk_package_list;</p>
<p> <br/> typedef struct _kdk_package_t{ <br/> char *name; // 包名 <br/> char *version; // 版本号 <br/> char *section; // 包类型 <br/> char *status; // 状态 <br/> unsigned long size_kb; // 包大小 <br/> struct _kdk_package_t **depends; // 依赖包 <br/> }kdk_package_t;</p>
<p>On error, return <b>NULL.</b></p> <h2>EXAMPLES</h2>
<pre>#include &quot;libkypackages.h&quot;
#include &lt;stdio.h&gt;
static void print_package(kdk_package_t *package)
{
    printf(&quot;包名：%s&quot;, package-&gt;name);
    printf(&quot;版本号：%s&quot;, package-&gt;version);
    printf(&quot;包类型：%s&quot;, package-&gt;section);
    printf(&quot;包状态：%s&quot;, package-&gt;status);
    printf(&quot;包大小：%lu0, package-&gt;size_kb);
}
int main()
{
    kdk_package_list *list = kdk_package_get_packagelist();
    printf(&quot;系统中一共%u个软件包0, list-&gt;nums);
    for (size_t i = 0; i &lt; list-&gt;nums; i ++)
    {
        print_package(list-&gt;list[i]);
    }
    kdk_package_free_packagelist(list);
    printf(&quot;Evolution是否安装：%s0, kdk_package_is_installed(&quot;evolution&quot;, NULL) == 1 ? &quot;是&quot; : &quot;否&quot;);
    char *version = kdk_package_get_version(&quot;evolution&quot;);
    printf(&quot;Evolution版本号：%s0, version);
    free(version);
    return 0;
}
</pre> <h2>CONFORMING TO</h2>
<p>These functions are as per the withdrawn POSIX.1e draft specification. The following functions are Linux extensions: <b>kdk_package_free_packagelist</b>(), <b>kdk_package_get_version</b>() and <b>kdk_package_is_installed</b>().</p> <h2>SEE ALSO</h2>
<p><b>kdk_package_free_packagelist</b>(3), <b>kdk_package_get_version</b>(3) and <b>kdk_package_is_installed</b>(3).</p>
