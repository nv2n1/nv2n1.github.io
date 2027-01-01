---
title: "libkypackage(3)"
name: "libkypackage"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libkypackage/"
description: "kdk_package_get_packagelist, kdk_package_free_packagelist, kdk_package_get_version, kdk_package_is_installed – 获取包列表信息"
---

<p>kdk_package_get_packagelist, kdk_package_free_packagelist, kdk_package_get_version, kdk_package_is_installed – 获取包列表信息</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libkypackages.h&gt;
extern kdk_package_list* kdk_package_get_packagelist();
extern void kdk_package_free_packagelist(kdk_package_list *list);
extern char* kdk_package_get_version(const char *name);
extern int kdk_package_is_installed(const char *name, const char *version);
Link with -lkypackage.</code></pre><h2>Detailed Description</h2>
<p>This library contains package list information.</p> <h2>DATA STRUCTURES</h2>
<p>Structure <b>kdk_package_list</b> contains information related to a package list:</p>
<p><b>typedef struct {</b> <br/> unsigned int nums; <br/> kdk_package_t **list; <br/> } kdk_package_list;<b></b></p>
<p>There are other members not documented here, which are only meant for libkypackage internal use.</p>
<p>Structure <b>kdk_package_t</b> contains information related to a package specific information:</p>
<p><b>typedef struct _kdk_package_t {</b> <br/> char *name; // 包名 <br/> char *version; // 版本号 <br/> char *section; // 包类型 <br/> char *status; // 状态 <br/> unsigned long size_kb; // 包大小 <br/> struct _kdk_package_t **depends; // 依赖包 <br/> } kdk_package_t;<b></b></p>
<p>There are other members not documented here, which are only meant for libkypackage internal use.</p> <h2>RETURN VALUE</h2>
<p>The return value is generally specific to the individual function called.</p> <h2>CONFORMING TO</h2>
<p>These functions are as per the withdrawn POSIX.1e draft specification. The following functions are Linux extensions: <b>kdk_package_get_packagelist</b>(), <b>kdk_package_free_packagelist</b>(), <b>kdk_package_get_version</b>() and <b>kdk_package_is_installed</b>().</p> <h2>SEE ALSO</h2>
<p><b>kdk_package_get_packagelist</b>(3), <b>kdk_package_free_packagelist</b>(3), <b>kdk_package_get_version</b>(3) and <b>kdk_package_is_installed</b>(3).</p>
