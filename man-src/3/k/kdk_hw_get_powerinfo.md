---
title: "kdk_hw_get_powerinfo(3)"
name: "kdk_hw_get_powerinfo"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kdk_hw_get_powerinfo/"
description: "kdk_hw_get_powerinfo – 获取电源信息"
---

<p>kdk_hw_get_powerinfo – 获取电源信息</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libkyhw.h&gt;
extern struct Power *kdk_hw_get_powerinfo();
Link with -lkyhwinfo.</code></pre><h2>Detailed Description</h2>
<p>The main function of the interface is to obtain power supply information.</p> <h2>RETURN VALUE</h2>
<p>On success, returns a pointer to a <i>Power</i> structure containing power supply information.</p>
<p>The <i>Power</i> structure is defined in <i>&lt;libkyhw.h&gt;</i> as follows:</p>
<p> <br/> struct Power <br/> { <br/> char daemon_version[32]; <br/> bool on_battery; <br/> bool lid_is_closed; <br/> bool lid_is_present; <br/> char critical_action[32]; <br/> struct power_device *devices; <br/> };</p>
<p> <br/> struct power_device <br/> { <br/> char name[256]; <br/> char native_path[32]; <br/> bool power_supply; <br/> char updated[64]; <br/> bool has_history; <br/> bool has_statistics; <br/> bool is_persent; <br/> bool is_rechargeable; <br/> char state[32]; <br/> char warning_level[32]; <br/> double energy; <br/> double energy_empty; <br/> double energy_full; <br/> double energy_full_design; <br/> double energy_rate; <br/> double voltage; <br/> long time_to_empty; <br/> long time_to_full; <br/> double percentage; <br/> double temperature; <br/> double capacity; <br/> char technology[32]; <br/> bool online; <br/> char icon_name[64]; <br/> struct power_device *next; <br/> };</p>
<p>On error, return <b>NULL.</b></p> <h2>EXAMPLES</h2>
<pre>#include &quot;libkyhw.h&quot;
#include &lt;stdio.h&gt;
#include &lt;string.h&gt;
static _print_hw(struct HWInfo *hw)
{
    struct HWInfo *tmp = hw;
    while (tmp)
    {
        printf(&quot;model : %s0, tmp-&gt;model);
        printf(&quot;vendor : %s0, tmp-&gt;vendor);
        printf(&quot;device : %s0, tmp-&gt;device);
        printf(&quot;driver : %s0, tmp-&gt;driver);
        printf(&quot;revision : %s0, tmp-&gt;revision);
        printf(&quot;devicenum : %s0, tmp-&gt;devicenum);
        printf(&quot;clock : %s0, tmp-&gt;clock);
        printf(&quot;width : %s0, tmp-&gt;width);
        tmp = tmp-&gt;next;
    }
}
static void Traverse_hardware()
{
    struct HWInfo *keyboard = kdk_hw_get_hwinfo(3);
    printf(&quot;KeyBoard Info:0);
    _print_hw(keyboard);
    kdk_hw_free_hw(keyboard);
    struct HWInfo *mouse = kdk_hw_get_hwinfo(5);
    printf(&quot;Mouse Info:0);
    _print_hw(mouse);
    kdk_hw_free_hw(mouse);
    struct HWInfo *bound = kdk_hw_get_hwinfo(15);
    printf(&quot;Bound Info:0);
    _print_hw(bound);
    kdk_hw_free_hw(bound);
    struct HWInfo *cdrom = kdk_hw_get_hwinfo(23);
    printf(&quot;CDRom Info:0);
    _print_hw(cdrom);
    kdk_hw_free_hw(cdrom);
    struct HWInfo *camera = kdk_hw_get_hwinfo(27);
    printf(&quot;Camera Info:0);
    _print_hw(camera);
    kdk_hw_free_hw(camera);
}
static void Traverse_power()
{
    struct Power * power = kdk_hw_get_powerinfo();
    printf(&quot;on_battery : %s0, power-&gt;on_battery ? &quot;true&quot; : &quot;false&quot;);
    printf(&quot;lid_is_closed : %s0, power-&gt;lid_is_closed ? &quot;true&quot; : &quot;false&quot;);
    printf(&quot;lid_is_present : %s0, power-&gt;lid_is_present ? &quot;true&quot; : &quot;false&quot;);
    printf(&quot;daemon version : %s0, power-&gt;daemon_version);
    printf(&quot;critical action : %s0, power-&gt;critical_action);
    struct power_device *tmp = power-&gt;devices;
    while (tmp)
    {
        printf(&quot;name : %s0, tmp-&gt;name);
        printf(&quot;native path : %s0, tmp-&gt;native_path);
        printf(&quot;power supply : %s0, tmp-&gt;power_supply ? &quot;true&quot; : &quot;false&quot;);
        printf(&quot;updated : %s0, tmp-&gt;updated);
        printf(&quot;has history : %s0, tmp-&gt;has_history ? &quot;true&quot; : &quot;false&quot;);
        printf(&quot;has statistics : %s0, tmp-&gt;has_statistics ? &quot;true&quot; : &quot;false&quot;);
        printf(&quot;is persent: %s0, tmp-&gt;is_persent ? &quot;true&quot; : &quot;false&quot;);
        printf(&quot;is rechargeable : %s0, tmp-&gt;is_rechargeable ? &quot;true&quot; : &quot;false&quot;);
        printf(&quot;state : %s0, tmp-&gt;state);
        printf(&quot;waring level : %s0, tmp-&gt;warning_level);
        printf(&quot;energy : %0.2f0, tmp-&gt;energy);
        printf(&quot;energy empty : %0.2f0, tmp-&gt;energy_empty);
        printf(&quot;energy full: %0.2f0, tmp-&gt;energy_full);
        printf(&quot;energy full design : %0.2f0, tmp-&gt;energy_full_design);
        printf(&quot;energy rate : %0.2f0, tmp-&gt;energy_rate);
        printf(&quot;voltage : %0.2f0, tmp-&gt;voltage);
        printf(&quot;time to empty : %ld0, tmp-&gt;time_to_empty);
        printf(&quot;time to full : %ld0, tmp-&gt;time_to_full);
        printf(&quot;percentage : %0.2f0, tmp-&gt;percentage);
        printf(&quot;temperature : %0.2f0, tmp-&gt;temperature);
        printf(&quot;capacity : %0.2f0, tmp-&gt;capacity);
        printf(&quot;technology : %s0, tmp-&gt;technology);
        printf(&quot;online : %s0, tmp-&gt;online ? &quot;true&quot; : &quot;false&quot;);
        printf(&quot;icon name : %s0, tmp-&gt;icon_name);
        tmp = tmp-&gt;next;
    }
    kdk_hw_free_power_info(power);
}
int main(int argc, char *argv[])
{
    if (argc &lt; 2)
    {
        printf(&quot;please use like &gt;&gt; kyhwinfo-test --[target]0);
        printf(&quot;hardware&quot;);
        printf(&quot;power&quot;);
        printf(&quot;0);
        return 0;
    }
    if (0 == strcmp(argv[1], &quot;--hardware&quot;))
        Traverse_hardware();
    if (0 == strcmp(argv[1], &quot;--power&quot;))
        Traverse_power();
}
</pre> <h2>CONFORMING TO</h2>
<p>These functions are as per the withdrawn POSIX.1e draft specification. The following functions are Linux extensions: <b>kdk_hw_free_hw</b>(), <b>kdk_hw_get_hwinfo</b>() and <b>kdk_hw_free_power_info</b>().</p> <h2>SEE ALSO</h2>
<p><b>kdk_hw_free_hw</b>(3), <b>kdk_hw_get_hwinfo</b>(3) and <b>kdk_hw_free_power_info</b>(3).</p>
