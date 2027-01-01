---
title: "kdk_edid_get_character(3)"
name: "kdk_edid_get_character"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kdk_edid_get_character/"
description: "kdk_edid_get_character – 获取显示器edid未解析的字符串"
---

<p>kdk_edid_get_character – 获取显示器edid未解析的字符串</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libkyedid.h&gt;
extern char* kdk_edid_get_character(char *name);
Link with -lkyedid.</code></pre><h2>Detailed Description</h2>
<p>The main function of the interface is to obtain the string that the screen edid has not parsed.</p>
<p>The argument <i>name</i> is the current interface of the screen.</p> <h2>RETURN VALUE</h2>
<p>On success, returns the string that the screen edid has not parsed of type char*; The returned string needs to be released by <i>free</i></p>
<p>On error, return <b>NULL.</b></p> <h2>EXAMPLES</h2>
<pre>#include &quot;libkyedid.h&quot;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
int main()
{
    char** name = kdk_edid_get_interface();
    size_t count = 0;
    while (name[count])
    {
        printf(&quot;当前接口 = %s0, name[count]);
        float gamma = kdk_edid_get_gamma(name[count]);
        printf(&quot;gamma = %0.2f0, gamma);
        float size = kdk_edid_get_size(name[count]);
        printf(&quot;size = %0.1f0, size);
        char *max_resolution = kdk_edid_get_max_resolution(name[count]);
        printf(&quot;max_resolution = %s0, max_resolution);
        free(max_resolution);
        char *model = kdk_edid_get_model(name[count]);
        printf(&quot;model = %s0, model);
        free(model);
        char *area = kdk_edid_get_visible_area(name[count]);
        printf(&quot;area = %s0, area);
        free(area);
        char *manufacturer = kdk_edid_get_manufacturer(name[count]);
        printf(&quot;manufacturer = %s0, manufacturer);
        free(manufacturer);
        int week = kdk_edid_get_week(name[count]);
        printf(&quot;week = %d0, week);
        int year = kdk_edid_get_year(name[count]);
        printf(&quot;year = %d0, year);
        int primary = kdk_edid_get_primary(name[count]);
        printf(&quot;%s0, primary == 1 ? &quot;是&quot; : &quot;否&quot;);
        char *resolution = kdk_edid_get_resolution(name[count]);
        printf(&quot;resolution = %s0, resolution);
        free(resolution);
        char *ratio = kdk_edid_get_ratio(name[count]);
        printf(&quot;ratio = %s0, ratio);
        free(ratio);
        char *character = kdk_edid_get_character(name[count]);
        printf(&quot;character = %s0, character);
        free(character);
        printf(&quot;---------------------------------------0);
        count ++;
    }
    kdk_edid_freeall(name);
    return 0;
}
</pre> <h2>CONFORMING TO</h2>
<p>These functions are as per the withdrawn POSIX.1e draft specification. The following functions are Linux extensions: <b>kdk_edid_get_interface</b>(), <b>kdk_edid_get_gamma</b>(), <b>kdk_edid_get_size</b>(), <b>kdk_edid_get_max_resolution</b>(), <b>kdk_edid_get_model</b>(), <b>kdk_edid_get_visible_area</b>(), <b>kdk_edid_get_manufacturer</b>(), <b>kdk_edid_get_week</b>(), <b>kdk_edid_get_year</b>(), <b>kdk_edid_get_primary</b>(), <b>kdk_edid_get_resolution</b>(), <b>kdk_edid_get_ratio</b>() and <b>kdk_edid_freeall</b>().</p> <h2>SEE ALSO</h2>
<p><b>kdk_edid_get_interface</b>(3), <b>kdk_edid_get_gamma</b>(3), <b>kdk_edid_get_size</b>(3), <b>kdk_edid_get_max_resolution</b>(3), <b>kdk_edid_get_model</b>(3), <b>kdk_edid_get_visible_area</b>(3), <b>kdk_edid_get_manufacturer</b>(3), <b>kdk_edid_get_week</b>(3), <b>kdk_edid_get_year</b>(3), <b>kdk_edid_get_primary</b>(3), <b>kdk_edid_get_resolution</b>(3), <b>kdk_edid_get_ratio</b>(3) and <b>kdk_edid_freeall</b>(3).</p>
