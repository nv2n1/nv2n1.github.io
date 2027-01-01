---
title: "kdk_board_get_vendor(3)"
name: "kdk_board_get_vendor"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kdk_board_get_vendor/"
description: "kdk_board_get_vendor – 获取主板厂商"
---

<p>kdk_board_get_vendor – 获取主板厂商</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libkyboard.h&gt;
extern const char* kdk_board_get_vendor();
Link with -lkyhw.</code></pre><h2>Detailed Description</h2>
<p>The main function of the interface is to obtain mainboard manufacturer</p> <h2>RETURN VALUE</h2>
<p>On success, returns the mainboard manufacturer of type char*; The returned string needs to be released by <i>free</i></p>
<p>On error, return <b>NULL.</b></p> <h2>EXAMPLES</h2>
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
    free(name);
    free(vendor);
    free(date);
    free(serial);
    return 0;
}
</pre> <h2>CONFORMING TO</h2>
<p>These functions are as per the withdrawn POSIX.1e draft specification. The following functions are Linux extensions: <b>kdk_board_get_serial</b>(), <b>kdk_board_get_date</b>(), <b>kdk_board_get_name</b>() and <b>kdk_board_free</b>().</p> <h2>SEE ALSO</h2>
<p><b>kdk_board_get_serial</b>(3), <b>kdk_board_get_date</b>(3), <b>kdk_board_get_name</b>(3) and <b>kdk_board_free</b>(3).</p>
