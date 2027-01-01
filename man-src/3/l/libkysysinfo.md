---
title: "libkysysinfo(3)"
name: "libkysysinfo"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libkysysinfo/"
description: "libkysysinfo – 获取操作系统基础信息"
---

<p>kdk_system_get_architecture, kdk_system_get_systemName, kdk_system_get_version, kdk_system_get_activationStatus, kdk_system_get_serialNumber, kdk_system_get_kernelVersion, kdk_system_get_eUser, kdk_system_get_eUser_login_time, kdk_system_get_projectName, kdk_system_get_projectSubName, kdk_system_get_productFeatures, kdk_system_get_hostVirtType, kdk_system_get_hostCloudPlatform, kdk_system_is_zyj, kdk_system_get_version_detaile, kdk_system_get_resolving_power, kdk_system_get_systemCategory, kdk_system_get_startup_time, kdk_system_get_shutdown_time, kdk_get_host_vendor, kdk_get_host_product, kdk_get_host_serial, kdk_system_get_hostName, kdk_system_get_word, kdk_system_get_buildTime, kdk_resolving_freeall, kdk_hw_get_pci_info, kdk_hw_free_pci_info, kdk_system_get_appScene - 获取操作系统基础信息</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libkysysinfo.h&gt;
extern char* kdk_system_get_architecture();
extern char* kdk_system_get_systemName();
extern char* kdk_system_get_version(bool verbose);
extern int kdk_system_get_activationStatus(int *status_error_num, int *date_error_num);
extern char* kdk_system_get_serialNumber();
extern char* kdk_system_get_kernelVersion();
extern char* kdk_system_get_eUser();
extern char* kdk_system_get_eUser_login_time();
extern char* kdk_system_get_projectName();
extern char* kdk_system_get_projectSubName();
extern unsigned int kdk_system_get_productFeatures();
extern char* kdk_system_get_hostVirtType();
extern char* kdk_system_get_hostCloudPlatform();
extern bool kdk_system_is_zyj(void);
extern version_t kdk_system_get_version_detaile();
extern char** kdk_system_get_resolving_power();
extern char* kdk_system_get_systemCategory();
extern char** kdk_system_get_startup_time();
extern char** kdk_system_get_shutdown_time();
extern char *kdk_get_host_vendor();
extern char *kdk_get_host_product();
extern char *kdk_get_host_serial();
extern char *kdk_system_get_hostName();
extern int kdk_system_get_word();
extern char *kdk_system_get_buildTime();
extern inline void kdk_resolving_freeall(char **ptr);
extern struct KPci *kdk_hw_get_pci_info();
extern void kdk_hw_free_pci_info(struct KPci *info);
extern char *kdk_system_get_appScene();
Link with -lkysysinfo.</code></pre><h2>Detailed Description</h2>
<p>This library contains instantaneous information about the current system.</p> <h2>DATA STRUCTURES</h2>
<p>Structure <b>version_t</b> contains information related to a system version number and patch version number information:</p>
<p><b>typedef struct {</b> <br/> char *os_version; //系统版本 <br/> char *update_version; //补丁版本 <br/> } version_t;<b></b></p>
<p>There are other members not documented here, which are only meant for libkysysinfo internal use.</p>
<p>Structure <b>KPci</b> contains information related to a pci bus information:</p>
<p><b>struct KPci {</b> <br/> char slot_path[16]; <br/> char class_name[128]; <br/> char product_name[128]; <br/> unsigned char rev; <br/> char ss_name[256]; <br/> char driver_use[1024]; <br/> char **modules; <br/> int module_count; <br/> struct KPci *next; <br/> };<b></b></p>
<p>There are other members not documented here, which are only meant for libkysysinfo internal use.</p>
 <h2>RETURN VALUE</h2>
<p>The return value is generally specific to the individual function called.</p> <h2>CONFORMING TO</h2>
<p>These functions are as per the withdrawn POSIX.1e draft specification. The following functions are Linux extensions: <b>kdk_system_get_architecture</b>(), <b>kdk_system_get_systemName</b>(), <b>kdk_system_get_version</b>(), <b>kdk_system_get_serialNumber</b>(), <b>kdk_system_get_kernelVersion</b>(), <b>kdk_system_get_eUser</b>(), <b>kdk_system_get_eUser_login_time</b>(), <b>kdk_system_get_projectName</b>(), <b>kdk_system_get_projectSubName</b>(), <b>kdk_system_get_productFeatures</b>(), <b>kdk_system_get_hostVirtType</b>(), <b>kdk_system_get_hostCloudPlatform</b>(), <b>kdk_system_is_zyj</b>(), <b>kdk_system_get_version_detaile</b>(), <b>kdk_system_get_resolving_power</b>(), <b>kdk_system_get_systemCategory</b>(), <b>kdk_system_get_startup_time</b>(), <b>kdk_system_get_shutdown_time</b>(), <b>kdk_get_host_vendor</b>(), <b>kdk_get_host_product</b>(), <b>kdk_get_host_serial</b>(), <b>kdk_system_get_hostName</b>(), <b>kdk_system_get_word</b>(), <b>kdk_system_get_buildTime</b>(), <b>kdk_resolving_freeall</b>(), <b>kdk_hw_get_pci_info</b>(), <b>kdk_hw_free_pci_info</b>(), and <b>kdk_system_get_appScene</b>().</p> <h2>SEE ALSO</h2>
<p><b>kdk_system_get_architecture</b>(3), <b>kdk_system_get_systemName</b>(3), <b>kdk_system_get_version</b>(3), <b>kdk_system_get_activationStatus</b>(3), <b>kdk_system_get_serialNumber</b>(3), <b>kdk_system_get_kernelVersion</b>(3), <b>kdk_system_get_eUser</b>(3), <b>kdk_system_get_eUser_login_time</b>(3), <b>kdk_system_get_projectName</b>(3), <b>kdk_system_get_projectSubName</b>(3), <b>kdk_system_get_productFeatures</b>(3), <b>kdk_system_get_hostVirtType</b>(3), <b>kdk_system_get_hostCloudPlatform</b>(3), <b>kdk_system_is_zyj</b>(3), <b>kdk_system_get_version_detaile</b>(3), <b>kdk_system_get_resolving_power</b>(3), <b>kdk_system_get_systemCategory</b>(3), <b>kdk_system_get_startup_time</b>(3), <b>kdk_system_get_shutdown_time</b>(3), <b>kdk_get_host_vendor</b>(3), <b>kdk_get_host_product</b>(3), <b>kdk_get_host_serial</b>(3), <b>kdk_system_get_hostName</b>(3), <b>kdk_system_get_word</b>(3), <b>kdk_system_get_buildTime</b>(3), <b>kdk_resolving_freeall</b>(3), <b>kdk_hw_get_pci_info</b>(3), <b>kdk_hw_free_pci_info</b>(3), and <b>kdk_system_get_appScene</b>(3).</p>
