---
title: "kdk_get_diskinfo(3)"
name: "kdk_get_diskinfo"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kdk_get_diskinfo/"
description: "kdk_get_diskinfo – 获取指定磁盘的磁盘信息"
---

<p>kdk_get_diskinfo – 获取指定磁盘的磁盘信息</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libkydiskinfo.h&gt;
extern kdk_diskinfo *kdk_get_diskinfo(const char *diskname);
Link with -lkydiskinfo.</code></pre><h2>Detailed Description</h2>
<p>Based on the specified disk name <i>diskname,</i> such as absolute path such as <i>/dev/sda,</i> or <b>kdk_get_disklist()</b> function returns an element from a value to obtain disk information.</p> <h2>RETURN VALUE</h2>
<p>kdk_diskinfo is a structure that stores disk information, as follows:</p>
<p>typedef struct _kdk_diskinfo{ <br/> char *name; // 绝对路径 <br/> char *vendor; // 制造商 <br/> char *model; // 型号 <br/> char *serial; // 序列号</p>
<p> <br/> kdk_disk_type disk_type; // 磁盘类型，固态 or 机械 or 混合 <br/> kdk_disk_interface_type inter_type; // 接口类型 <br/> unsigned int rpm; // 转速，注意固态是没有转速概念的</p>
<p> <br/> unsigned long long sectors_num; // 扇区数量 <br/> unsigned int sector_size; // 每个扇区的字节数 <br/> float total_size_MiB; // 磁盘容量，MiB为单位</p>
<p> <br/> unsigned int partition_nums; // 该磁盘/分区下的子分区数量 <br/> char *uuid; // UUID <br/> short mounted; // 是否已挂载 <br/> char *mount_path; // 挂载路径 <br/> kdk_disk_format format; // 格式化类型 <br/> kdk_disk_partition_type part_type; // 分区类型 <br/> char *fwrev; //固件版本信息</p>
<p>}kdk_diskinfo;</p> <h2>EXAMPLES</h2>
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
<p>These functions are as per the withdrawn POSIX.1e draft specification. The following functions are Linux extensions: <b>kdk_get_disklist</b>(), <b>kdk_get_hard_disk</b>(), and <b>kdk_get_hard_disk_size</b>().</p> <h2>SEE ALSO</h2>
<p><b>kdk_get_disklist</b>(3), <b>kdk_free_disklist</b>(3), <b>kdk_free_diskinfo</b>(3)</p>
