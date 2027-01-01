---
title: "kdk_board_free(3)"
name: "kdk_board_free"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kdk_board_free/"
description: "kdk_board_free – 释放内存"
---

<p>kdk_board_free – 释放内存</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libkybios.h&gt;
extern void kdk_board_free(char *info);
Link with -lkyhw.</code></pre><h2>Detailed Description</h2>
<p>The main function of this interface is to release the string returned by the mainboard module interface.</p>
<p>The argument <i>info</i> is the return value of the <b>kdk_board_get_name,</b> <b>kdk_board_get_vendor,</b> <b>kdk_board_get_serial,</b> or <b>kdk_board_get_date</b> of the functions</p> <h2>RETURN VALUE</h2>
<p>No return value</p> <h2>EXAMPLES</h2>
<pre>#include &quot;stdio.h&quot;
#include &quot;libkyboard.h&quot;
int main()
{
    char *name = kdk_board_get_name();
    char *vendor = kdk_board_get_vendor();
    char *date = kdk_board_get_date();
    char *serial = kdk_board_get_serial();
    printf(&quot;name : %s&quot;, name);
    printf(&quot;vendor : %s&quot;, vendor);
    printf(&quot;date : %s&quot;, date);
    printf(&quot;serial : %s&quot;, serial);
    kdk_board_free(name);
    kdk_board_free(vendor);
    kdk_board_free(date);
    kdk_board_free(serial);
    return 0;
}</pre> <h2>CONFORMING TO</h2>
<p>These functions are as per the withdrawn POSIX.1e draft specification. The following functions are Linux extensions: <b>kdk_board_get_serial</b>(), <b>kdk_board_get_date</b>(), <b>kdk_board_get_name</b>() and <b>kdk_board_get_vendor</b>().</p> <h2>SEE ALSO</h2>
<p><b>kdk_board_get_serial</b>(3), <b>kdk_board_get_date</b>(3), <b>kdk_board_get_name</b>(3) and <b>kdk_board_get_vendor</b>(3).</p>
