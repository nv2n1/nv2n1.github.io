---
title: "kdk_package_is_installed(3)"
name: "kdk_package_is_installed"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kdk_package_is_installed/"
description: "kdk_package_is_installed – 检测指定包名的软件包是否正确安装"
---

<p>kdk_package_is_installed – 检测指定包名的软件包是否正确安装</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libkynetinfo.h&gt;
extern int kdk_package_is_installed(const char *name, const char *version);
Link with -lkynetinfo.</code></pre><h2>Detailed Description</h2>
<p>The main function of the interface is to detect whether the package with the specified package name is installed correctly.</p>
<p>The argument <i>name</i> is the package name.</p>
<p>The argument <i>version</i> is the package version.</p> <h2>RETURN VALUE</h2>
<p>On success, return <b>0.</b></p>
<p>On error, return <b>-1.</b></p> <h2>EXAMPLES</h2>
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
<p>These functions are as per the withdrawn POSIX.1e draft specification. The following functions are Linux extensions: <b>kdk_package_get_packagelist</b>(), <b>kdk_package_free_packagelist</b>() and <b>kdk_package_get_version</b>().</p> <h2>SEE ALSO</h2>
<p><b>kdk_package_get_packagelist</b>(3), <b>kdk_package_free_packagelist</b>(3) and <b>kdk_package_get_version</b>(3).</p>
