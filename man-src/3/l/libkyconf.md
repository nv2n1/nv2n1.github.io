---
title: "libkyconf(3)"
name: "libkyconf"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libkyconf/"
description: "libkyconf – KYSDK配置文件处理库，支持标准格式、XML(未实现)、JSON(未实现)的配置文件处理，包括配置文件的读与写操作"
---

<p>libkyconf – KYSDK配置文件处理库，支持标准格式、XML(未实现)、JSON(未实现)的配置文件处理，包括配置文件的读与写操作</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libkyconf.h&gt;</code></pre><h3>Functions</h3><p>int kdk_conf_init (const char *confpath) 初始化配置文件 void kdk_conf_destroy (int id) 销毁指定的配置文件句柄 int kdk_conf_reload (int id) 重新载入配置文件 const char * kdk_conf_get_value (int id, const char *group, const char *key) 获取指定配置项的值 char **const kdk_conf_list_key (int id, const char *group) 列举id对应配置文件的指定Group下的key值，结尾以NULL指针表示 char **const kdk_conf_list_group (int id) 列举id对应配置文件的所有Group，结尾以NULL指针表示 void kdk_config_freeall (char **ptr) 用于回收字符串列表</p><h2>Detailed Description</h2>
<p>KYSDK配置文件处理库，支持标准格式、XML(未实现)、JSON(未实现)的配置文件处理，包括配置文件的读与写操作</p>
 <h2>CONFORMING TO</h2>
<p>These functions are as per the withdrawn POSIX.1e draft specification. The following functions are Linux extensions: <b>kdk_conf_init</b>(), <b>kdk_conf_destroy</b>(), <b>kdk_conf_reload</b>(), <b>kdk_conf_get_value</b>(), <b>kdk_conf_list_key</b>(), <b>kdk_conf_list_group</b>() and <b>kdk_config_freeall</b>().</p> <h2>SEE ALSO</h2>
<p><b>kdk_conf_init</b>(3), <b>kdk_conf_destroy</b>(3), <b>kdk_conf_reload</b>(3), <b>kdk_conf_get_value</b>(3), <b>kdk_conf_list_key</b>(3), <b>kdk_conf_list_group</b>(3) and <b>kdk_config_freeall</b>(3).</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libkyconf.h from the source code.</p>
