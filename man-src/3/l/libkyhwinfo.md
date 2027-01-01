---
title: "libkyhwinfo(3)"
name: "libkyhwinfo"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libkyhwinfo/"
description: "kdk_hw_get_hwinfo, kdk_hw_free_hw, kdk_hw_get_powerinfo, kdk_hw_free_power_info – 获取键盘，鼠标，声卡，光驱，usb和电源硬件信息"
---

<p>kdk_hw_get_hwinfo, kdk_hw_free_hw, kdk_hw_get_powerinfo, kdk_hw_free_power_info – 获取键盘，鼠标，声卡，光驱，usb和电源硬件信息</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libkyhw.h&gt;
extern struct HWInfo *kdk_hw_get_hwinfo(int type);
extern void kdk_hw_free_hw(struct HWInfo *list);
extern struct Power *kdk_hw_get_powerinfo();
extern void kdk_hw_free_power_info(struct Power *info);
Link with -lkyhwinfo.</code></pre><h2>Detailed Description</h2>
<p>This library contains keyboard, mouse, sound card, optical drive, USB and power supply hardware information.</p> <h2>DATA STRUCTURES</h2>
<p>Structure <b>HWInfo</b> contains information related to a keyboard, mouse, sound card, optical drive, USB hardware information:</p>
<p><b>struct HWInfo {</b> <br/> char model[ATTRSIZE]; <br/> char vendor[ATTRSIZE]; <br/> char device[ATTRSIZE]; <br/> char driver[ATTRSIZE]; <br/> char revision[ATTRSIZE]; <br/> char busid[ATTRSIZE]; <br/> char devicenum[ATTRSIZE]; <br/> char width[8]; <br/> char clock[8]; <br/> struct HWInfo *next; <br/> };<b></b></p>
<p>There are other members not documented here, which are only meant for libkyhwinfo internal use.</p>
<p>Structure <b>Power</b> contains information related to a power supply information:</p>
<p><b>struct Power {</b> <br/> char daemon_version[32]; <br/> bool on_battery; <br/> bool lid_is_closed; <br/> bool lid_is_present; <br/> char critical_action[32]; <br/> struct power_device *devices; <br/> };<b></b></p>
<p>There are other members not documented here, which are only meant for libkyhwinfo internal use.</p>
<p>Structure <b>power_device</b> contains information related to a power supply specific information:</p>
<p><b>struct power_device {</b> <br/> char name[256]; <br/> char native_path[32]; <br/> bool power_supply; <br/> char updated[64]; <br/> bool has_history; <br/> bool has_statistics; <br/> bool is_persent; <br/> bool is_rechargeable; <br/> char state[32]; <br/> char warning_level[32]; <br/> double energy; <br/> double energy_empty; <br/> double energy_full; <br/> double energy_full_design; <br/> double energy_rate; <br/> double voltage; <br/> long time_to_empty; <br/> long time_to_full; <br/> double percentage; <br/> double temperature; <br/> double capacity; <br/> char technology[32]; <br/> bool online; <br/> char icon_name[64]; <br/> struct power_device *next; <br/> };<b></b></p>
<p>There are other members not documented here, which are only meant for libkyhwinfo internal use.</p> <h2>RETURN VALUE</h2>
<p>The return value is generally specific to the individual function called.</p> <h2>CONFORMING TO</h2>
<p>These functions are as per the withdrawn POSIX.1e draft specification. The following functions are Linux extensions: <b>kdk_hw_get_hwinfo</b>(), <b>kdk_hw_free_hw</b>(), <b>kdk_hw_get_powerinfo</b>() and <b>kdk_hw_free_power_info</b>().</p> <h2>SEE ALSO</h2>
<p><b>kdk_hw_get_hwinfo</b>(3), <b>kdk_hw_free_hw</b>(3), <b>kdk_hw_get_powerinfo</b>(3) and <b>kdk_hw_free_power_info</b>(3).</p>
