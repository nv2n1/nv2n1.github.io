---
title: "kdk_free_disklist(3)"
name: "kdk_free_disklist"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kdk_free_disklist/"
description: "kdk_get_disklist – 释放由kdk_get_disklist返回的磁盘列表"
---

<p>kdk_get_disklist – 释放由kdk_get_disklist返回的磁盘列表</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libkydiskinfo.h&gt;
extern void kdk_free_disklist(char** disklist);
Link with -lkydiskinfo.</code></pre><h2>Detailed Description</h2>
<p>The main function of the interface is to recycle a list of strings of type char **;</p>
<p>The argument <i>ptr</i> is a list of strings of type char **.</p> <h2>RETURN VALUE</h2>
<p>No return value</p> <h2>EXAMPLES</h2>
<pre>#include &quot;libkydiskinfo.h&quot;
#include &lt;stdio.h&gt;
int main()
{
    char **disklist = kdk_get_disklist();
    for (int i = 0; disklist[i]; i ++)
    {
        printf(&quot;%s0, disklist[i]);
    }
    kdk_free_disklist(disklist);
    return 0;
}</pre> <h2>CONFORMING TO</h2>
<p>These functions are as per the withdrawn POSIX.1e draft specification. The following functions are Linux extensions: <b>kdk_get_diskinfo</b>(), <b>kdk_get_hard_disk</b>(), and <b>kdk_get_hard_disk_size</b>().</p> <h2>SEE ALSO</h2>
<p><b>kdk_get_disklist</b>(3), <b>kdk_get_diskinfo</b>(3), <b>kdk_free_diskinfo</b>(3)</p>
