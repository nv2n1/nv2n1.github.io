---
title: "kdk_system_get_hostVirtType(3)"
name: "kdk_system_get_hostvirttype"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kdk_system_get_hostvirttype/"
description: "kdk_system_get_hostVirtType – 获取操作系统宿主机的虚拟机类型"
---

<p>kdk_system_get_hostVirtType – 获取操作系统宿主机的虚拟机类型</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libkysysinfo.h&gt;
extern char* kdk_system_get_hostVirtType();
Link with -lkysysinfo.</code></pre><h2>Detailed Description</h2>
<p>The main function of the interface is to obtain the virtual machine type of the operating system host.</p> <h2>RETURN VALUE</h2>
<p>On success, returns the virtual machine type of type char*; The content is [none, qemu, kvm, zvm, vmware, hyper-v, orcale virtualbox, xen, bochs, uml, parallels, bhyve, qnx, arcn, openvz, lxc, lxc-libvirt, systemd-nspawn, docker, podman, rkt, wsl]， where <i>none</i> indicates running in a physical environment; Other strings represent specific virtual environment types; The returned string needs to be released by <i>free</i></p>
<p>On error, return <b>NULL.</b></p> <h2>EXAMPLES</h2>
<pre>#include &lt;libkysysinfo.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
int main()
{
    char *res = kdk_system_get_architecture();
    printf(&quot;架构：%s0, res);
    free(res);
    res = kdk_system_get_systemName();
    printf(&quot;系统名称：%s0, res);
    free(res);
    res = kdk_system_get_version(0);
    printf(&quot;系统简略版本：%s0, res);
    free(res);
    res = kdk_system_get_version(1);
    printf(&quot;系统详细版本：%s0, res);
    free(res);
    res = kdk_system_get_kernelVersion();
    printf(&quot;内核版本：%s0, res);
    free(res);
    res = kdk_system_get_serialNumber();
    printf(&quot;序列号：%s0, res);
    free(res);
    int p;
    int d;
    int act = kdk_system_get_activationStatus(&amp;p,&amp;d);
    printf(&quot;--------------0);
    printf(&quot;激活状态码：%d0,act);
    printf(&quot;激活状态：%s0, act == 1 ? &quot;已激活&quot; : act == 0 ? &quot;未激活&quot; : &quot;已过期&quot;);
    res = kdk_system_get_eUser();
    printf(&quot;当前用户：%s0, res);
    // free(res);
    res = kdk_system_get_eUser_login_time();
    printf(&quot;登录时间：%s0, res);
    res = kdk_system_get_projectName();
    printf(&quot;项目编号名：%s0, res);
    free(res);
    int zyj = kdk_system_is_zyj();
    printf(&quot;专用机：%s0, zyj == 0 ? &quot;非专用机&quot;:&quot;专用机&quot;);
    res = kdk_system_get_hostVirtType();
    printf(&quot;虚拟机类型：%s0, res);
    free(res);
    res = kdk_system_get_hostCloudPlatform();
    printf(&quot;云平台类型：%s0, res);
    free(res);
    version_t test = kdk_system_get_version_detaile( );
    printf(&quot;test.os_version = %s0,test.os_version);
    printf(&quot;test.update_version = %s0,test.update_version);
    char** name = kdk_system_get_resolving_power();
    // printf(&quot;name = %s0, name);
    size_t count = 0;
    while (name[count])
    {
        printf(&quot;No. %d %s0, count + 1, name[count]);
        count ++;
    }
    kdk_resolving_freeall(name);
    char *ver = kdk_system_get_systemCategory();
    printf(&quot;系统硬件版本类别 = %s0, ver);
    free(ver);
    // ver = kdk_system_get_cloudPlatformType();
    // printf(&quot;云平台类型 = %s0, ver);
    // free(ver);
    char **ud_time = kdk_system_get_startup_time();
    count = 0;
    while (ud_time[count])
    {
        printf(&quot;开机时间 = %s0, ud_time[count]);
        count++;
    }
    kdk_resolving_freeall(ud_time);
    
    ud_time = kdk_system_get_shutdown_time();
    count = 0;
    while (ud_time[count])
    {
        printf(&quot;关机时间 = %s0, ud_time[count]);
        count++;
    }
    kdk_resolving_freeall(ud_time);
    res = kdk_get_host_vendor();
    printf(&quot;整机制造商 = %s0, res);
    free(res);
    res = kdk_get_host_product();
    printf(&quot;整机型号 = %s0, res);
    free(res);
    res = kdk_get_host_serial();
    printf(&quot;整机序列号 = %s0, res);
    free(res);
    res = kdk_system_get_buildTime();
    printf(&quot;构建时间：%s0, res);
    free(res);
    res = kdk_system_get_hostName();
    printf(&quot;主机名：%s0, res);
    free(res);
    printf(&quot;系统位数：%d0, kdk_system_get_word());
    struct KPci *pci = kdk_hw_get_pci_info();
    struct KPci *tmp = pci;
    while (tmp)
    {
        printf(&quot;slot path : %s0, tmp-&gt;slot_path);
        printf(&quot;class name :%s0, tmp-&gt;class_name);
        printf(&quot;product name :%s0, tmp-&gt;product_name);
        printf(&quot;rev :%02x0, tmp-&gt;rev);
        printf(&quot;subsystem name :%s0, tmp-&gt;ss_name);
        printf(&quot;driver user :%s0, tmp-&gt;driver_use);
        printf(&quot;modules :&quot;);
        for(int i = 0; i &lt; tmp-&gt;module_count; i++)
        {
            printf(&quot;%s&quot;, tmp-&gt;modules[i]);
        }
        printf(&quot;0);
        tmp = tmp-&gt;next;
    }
    kdk_hw_free_pci_info(pci);
    res = kdk_system_get_appScene();
    printf(&quot;应用场景：%s0, res);
    free(res);
    
    return 0;
}
</pre> <h2>CONFORMING TO</h2>
<p>These functions are as per the withdrawn POSIX.1e draft specification. The following functions are Linux extensions: <b>kdk_system_get_systemName</b>(), <b>kdk_system_get_architecture</b>(), <b>kdk_system_get_activationStatus</b>(), <b>kdk_system_get_version</b>(), <b>kdk_system_get_serialNumber</b>(), <b>kdk_system_get_kernelVersion</b>(), <b>kdk_system_get_eUser</b>(), <b>kdk_system_get_eUser_login_time</b>(), <b>kdk_system_get_projectName</b>(), <b>kdk_system_get_projectSubName</b>(), <b>kdk_system_get_productFeatures</b>(), <b>kdk_system_get_hostCloudPlatform</b>(), <b>kdk_system_is_zyj</b>(), <b>kdk_system_get_version_detaile</b>(), <b>kdk_system_get_resolving_power</b>(), <b>kdk_system_get_systemCategory</b>(), <b>kdk_system_get_startup_time</b>(), <b>kdk_system_get_shutdown_time</b>(), <b>kdk_get_host_vendor</b>(), <b>kdk_get_host_product</b>(), <b>kdk_get_host_serial</b>(), <b>kdk_system_get_hostName</b>(), <b>kdk_system_get_word</b>(), <b>kdk_system_get_buildTime</b>(), <b>kdk_resolving_freeall</b>(), <b>kdk_hw_get_pci_info</b>(), <b>kdk_hw_free_pci_info</b>(), and <b>kdk_system_get_appScene</b>().</p> <h2>SEE ALSO</h2>
<p><b>kdk_system_get_systemName</b>(3), <b>kdk_system_get_architecture</b>(3), <b>kdk_system_get_version</b>(3), <b>kdk_system_get_activationStatus</b>(3), <b>kdk_system_get_serialNumber</b>(3), <b>kdk_system_get_kernelVersion</b>(3), <b>kdk_system_get_eUser</b>(3), <b>kdk_system_get_eUser_login_time</b>(3), <b>kdk_system_get_projectName</b>(3), <b>kdk_system_get_projectSubName</b>(3), <b>kdk_system_get_productFeatures</b>(3), <b>kdk_system_get_hostCloudPlatform</b>(3), <b>kdk_system_is_zyj</b>(3), <b>kdk_system_get_version_detaile</b>(3), <b>kdk_system_get_resolving_power</b>(3), <b>kdk_system_get_systemCategory</b>(3), <b>kdk_system_get_startup_time</b>(3), <b>kdk_system_get_shutdown_time</b>(3), <b>kdk_get_host_vendor</b>(3), <b>kdk_get_host_product</b>(3), <b>kdk_get_host_serial</b>(3), <b>kdk_system_get_hostName</b>(3), <b>kdk_system_get_word</b>(3), <b>kdk_system_get_buildTime</b>(3), <b>kdk_resolving_freeall</b>(3), <b>kdk_hw_get_pci_info</b>(3), <b>kdk_hw_free_pci_info</b>(3), and <b>kdk_system_get_appScene</b>(3).</p>
