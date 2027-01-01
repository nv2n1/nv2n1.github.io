---
title: "kdk_bluetooth_get_dev_version(3)"
name: "kdk_bluetooth_get_dev_version"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kdk_bluetooth_get_dev_version/"
description: "kdk_bluetooth_get_dev_version – 获取蓝牙的设备id"
---

<p>kdk_bluetooth_get_dev_version – 获取蓝牙的设备id</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libkybluetooth.h&gt;
extern char* kdk_bluetooth_get_dev_version(int num);
Link with -lkybluetooth.</code></pre><h2>Detailed Description</h2>
<p>The main function of the interface is to obtain the device version of Bluetooth.</p>
<p>The argument <i>num</i> is the number of Bluetooth devices, starting from 0, 0 represents 1, and so on.</p> <h2>RETURN VALUE</h2>
<p>On success, returns the device Bluetooth version of type char*; The returned string needs to be released by <i>free</i></p>
<p>On error, return <b>NULL.</b></p> <h2>EXAMPLES</h2>
<pre>#include &quot;libkybluetooth.h&quot;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
int main()
{
    int i = 0;
    char *manufacturer = &quot; &quot;;
    char *version = &quot; &quot;;
    char *name = &quot; &quot;;
    char *address = &quot; &quot;;
    char *link_mode  =&quot; &quot;; 
    char *link_policy =&quot; &quot;;
    char *scomtu = &quot; &quot;;
    char *alcmtu = &quot; &quot;;
    char *packettype = &quot; &quot;;
    char *features = &quot; &quot;;
    char *bus = &quot; &quot;;
    int **id = kdk_bluetooth_get_device_id();
    do
    { 
        printf(&quot;id = %d0,id[i]);
        manufacturer = kdk_bluetooth_get_manufacturer(i);
        printf(&quot;manufacturer: %s0, manufacturer);
        free(manufacturer);
        version = kdk_bluetooth_get_dev_version(i);
        printf(&quot;version: %s0, version);
        free(version);
        name = kdk_bluetooth_get_name(id[i]);
        printf(&quot;name: %s0, name);
        address = kdk_bluetooth_get_address(id[i]);
        printf(&quot;address: %s0, address);
        link_mode = kdk_bluetooth_get_link_mode(id[i]);
        printf(&quot;link_mode: %s0, link_mode);
        link_policy = kdk_bluetooth_get_link_policy(id[i]);
        printf(&quot;link_policy: %s0, link_policy);
        scomtu = kdk_bluetooth_get_scomtu(id[i]);
        printf(&quot;scomtu: %s0, scomtu);
        alcmtu = kdk_bluetooth_get_alcmtu(id[i]);
        printf(&quot;alcmtu: %s0, alcmtu);
        packettype = kdk_bluetooth_get_packettype(id[i]);
        printf(&quot;packettype: %s0, packettype);
        features = kdk_bluetooth_get_features(id[i]);
        printf(&quot;features: %s0, features);
        bus = kdk_bluetooth_get_bus(id[i]);
        printf(&quot;bus: %s0, bus);
        i++;
    }while(id[i]);
    return 0;
} 
</pre> <h2>CONFORMING TO</h2>
<p>These functions are as per the withdrawn POSIX.1e draft specification. The following functions are Linux extensions: <b>kdk_bluetooth_get_device_id</b>(), <b>kdk_bluetooth_get_manufacturer</b>(), <b>kdk_bluetooth_get_name</b>(), <b>kdk_bluetooth_get_address</b>(), <b>kdk_bluetooth_get_link_mode</b>(), <b>kdk_bluetooth_get_link_policy</b>(), <b>kdk_bluetooth_get_bus</b>(), <b>kdk_bluetooth_get_scomtu</b>(), <b>kdk_bluetooth_get_alcmtu</b>(), <b>kdk_bluetooth_get_packettype</b>() and <b>kdk_bluetooth_get_features</b>().</p> <h2>SEE ALSO</h2>
<p><b>kdk_bluetooth_get_device_id</b>(3), <b>kdk_bluetooth_get_manufacturer</b>(3), <b>kdk_bluetooth_get_name</b>(3), <b>kdk_bluetooth_get_address</b>(3), <b>kdk_bluetooth_get_link_mode</b>(3), <b>kdk_bluetooth_get_link_policy</b>(3), <b>kdk_bluetooth_get_bus</b>(3), <b>kdk_bluetooth_get_scomtu</b>(3), <b>kdk_bluetooth_get_alcmtu</b>(3), <b>kdk_bluetooth_get_packettype</b>(3) and <b>kdk_bluetooth_get_features</b>(3).</p>
