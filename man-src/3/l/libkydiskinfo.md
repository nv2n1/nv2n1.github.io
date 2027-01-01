---
title: "libkydiskinfo(3)"
name: "libkydiskinfo"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libkydiskinfo/"
description: "libkydiskinfo – 获取磁盘信息"
---

<p>kdk_get_disklist, kdk_free_disklist, kdk_get_diskinfo, kdk_get_hard_disk, kdk_get_hard_disk_size, kdk_get_hard_fwrev, kdk_get_hard_type, kdk_get_hard_model, kdk_get_hard_serial, kdk_get_hard_vendor, kdk_free_diskinfo - 获取磁盘信息</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libkydiskinfo.h&gt;
extern char** kdk_get_disklist();
extern void kdk_free_disklist(char** disklist);
extern kdk_diskinfo *kdk_get_diskinfo(const char *diskname);
extern char** kdk_get_hard_disk();
extern char* kdk_get_hard_disk_size(const char *hardname);
extern char* kdk_get_hard_fwrev(const char *hardname);
extern char* kdk_get_hard_type(const char *hardname);
extern char* kdk_get_hard_model(const char *hardname);
extern char* kdk_get_hard_serial(const char *hardname);
extern char* kdk_get_hard_vendor(const char *hardname);
extern void kdk_free_diskinfo(kdk_diskinfo *disk);
Link with -lkydiskinfo.</code></pre><h2>Detailed Description</h2>
<p>This library contains disk information.</p> <h2>DATA STRUCTURES</h2>
<p>Structure <b>kdk_diskinfo</b> contains information related to a disk:</p>
<p><b>typedef struct _kdk_diskinfo {</b> <br/> char *name; // 绝对路径 <br/> char *vendor; // 制造商 <br/> char *model; // 型号 <br/> char *serial; // 序列号</p>
<p> <br/> kdk_disk_type disk_type; // 磁盘类型，固态 or 机械 or 混合 <br/> kdk_disk_interface_type inter_type; // 接口类型 <br/> unsigned int rpm; // 转速，注意固态是没有转速概念的</p>
<p> <br/> unsigned long long sectors_num; // 扇区数量 <br/> unsigned int sector_size; // 每个扇区的字节数 <br/> float total_size_MiB; // 磁盘容量，MiB为单位</p>
<p> <br/> unsigned int partition_nums; // 该磁盘/分区下的子分区数量 <br/> char *uuid; // UUID <br/> short mounted; // 是否已挂载 <br/> char *mount_path; // 挂载路径 <br/> kdk_disk_format format; // 格式化类型 <br/> kdk_disk_partition_type part_type; // 分区类型 <br/> char *fwrev; //固件版本信息 <br/> }kdk_diskinfo;<b></b></p>
<p>There are other members not documented here, which are only meant for libkydiskinfo internal use.</p> <h2>RETURN VALUE</h2>
<p>The return value is generally specific to the individual function called.</p> <h2>CONFORMING TO</h2>
<p>These functions are as per the withdrawn POSIX.1e draft specification. The following functions are Linux extensions: <b>kdk_get_disklist</b>(), <b>kdk_get_diskinfo</b>(), <b>kdk_get_hard_disk</b>(), and <b>kdk_get_hard_disk_size</b>().</p> <h2>SEE ALSO</h2>
<p><b>kdk_free_disklist</b>(3), <b>kdk_get_diskinfo</b>(3), <b>kdk_free_diskinfo</b>(3) <b>kdk_get_disklist</b>(3)</p>
