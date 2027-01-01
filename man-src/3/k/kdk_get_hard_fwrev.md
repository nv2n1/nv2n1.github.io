---
title: "kdk_get_hard_fwrev(3)"
name: "kdk_get_hard_fwrev"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kdk_get_hard_fwrev/"
description: "kdk_get_hard_fwrev – 获取硬盘固态版本"
---

<p>kdk_get_hard_fwrev – 获取硬盘固态版本</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libkydiskinfo.h&gt;
extern char* kdk_get_hard_fwrev(const char *diskname);
Link with -lkydiskinfo.</code></pre><h2>Detailed Description</h2>
<p>Based on the specified disk name <i>diskname,</i> such as absolute path such as <i>/dev/sda,</i> or <b>kdk_get_hard_disk()</b> function returns an element in the value to obtain the firmware version information of the hard drive.</p> <h2>RETURN VALUE</h2>
<p>On success, return to the hard drive firmware version; The returned string needs to be released by <i>free</i></p>
<p>On error, return <b>NULL.</b></p> <h2>EXAMPLES</h2>
<pre>#include &quot;libkydiskinfo.h&quot;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
static void display_disk_info(kdk_diskinfo *di)
{
    printf(&quot;---------------%s------------------0, di-&gt;name);
    printf(&quot;Disk Sectors:%llu0, di-&gt;sectors_num);
    printf(&quot;Disk Sector Size:%u0, di-&gt;sector_size);
    printf(&quot;Disk Size:%f MiB0, di-&gt;total_size_MiB);
    printf(&quot;Disk Model:%s0, di-&gt;model ? di-&gt;model : &quot;None&quot;);
    printf(&quot;Disk Serial:%s0, di-&gt;serial ? di-&gt;serial : &quot;None&quot;);
    printf(&quot;Disk Partition Number:%u0, di-&gt;partition_nums);
    printf(&quot;Disk Type:%d0, di-&gt;disk_type);
    printf(&quot;Disk fwrev:%s0, di-&gt;fwrev);
}
static void display_disk_list(char **disklist)
{
    int count = 0;
    while (disklist[count])
    {
        printf(&quot;No. %d %s0, count + 1, disklist[count]);
        count ++;
    }
}
int main()
{
    char **disklist = kdk_get_disklist();
    // display_disk_list(disklist);
    for (int i = 0; disklist[i]; i++)
    {
        kdk_diskinfo *sdainfo = kdk_get_diskinfo(disklist[i]);
        if (!sdainfo)
        {
            printf(&quot;[%s]Get disk info error.0, disklist[i]);
            continue;
        }
        display_disk_info(sdainfo);
        kdk_free_diskinfo(sdainfo);
    }
    kdk_free_disklist(disklist);
    char **di = kdk_get_hard_disk();
    size_t num = 0;
    while (di[num])
    {
        printf(&quot;No. %ld %s0, num + 1, di[num]);
        char *res = kdk_get_hard_disk_size(di[num]);
        printf(&quot;容量 = %s0, res);
        free(res);
        res = kdk_get_hard_fwrev(di[num]);
        printf(&quot;固态版本 = %s0, res);
        free(res);
        res = kdk_get_hard_vendor(di[num]);
        printf(&quot;厂商 = %s0, res);
        free(res);
        res = kdk_get_hard_type(di[num]);
        printf(&quot;类型 = %s0, res);
        free(res);
        res = kdk_get_hard_model(di[num]);
        printf(&quot;型号 = %s0, res);
        free(res);
        res =kdk_get_hard_serial(di[num]);
        printf(&quot;序列号 = %s0, res);
        free(res);
        num ++;
    }
    kdk_free_disklist(di);
    return 0;
}
</pre> <h2>CONFORMING TO</h2>
<p>These functions are as per the withdrawn POSIX.1e draft specification. The following functions are Linux extensions: <b>kdk_get_hard_disk</b>(), <b>kdk_free_disklist</b>(), <b>kdk_get_hard_disk_size</b>(), <b>kdk_get_hard_type</b>(), <b>kdk_get_hard_model</b>(), <b>kdk_get_hard_serial</b>(), and <b>kdk_get_hard_vendor</b>().</p> <h2>SEE ALSO</h2>
<p><b>kdk_free_disklist</b>(3), <b>kdk_get_hard_disk_size</b>(3), <b>kdk_get_hard_type</b>(3), <b>kdk_get_hard_model</b>(3), <b>kdk_get_hard_serial</b>(3), <b>kdk_get_hard_vendor</b>(3), <b>kdk_get_hard_disk</b>(3).</p>
