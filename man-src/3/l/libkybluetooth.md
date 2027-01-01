---
title: "libkybluetooth(3)"
name: "libkybluetooth"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libkybluetooth/"
description: "libkybluetooth – 获取蓝牙信息"
---

<p>kdk_bluetooth_get_device_id, kdk_bluetooth_get_manufacturer, kdk_bluetooth_get_dev_version, kdk_bluetooth_get_name, kdk_bluetooth_get_address, kdk_bluetooth_get_link_mode, kdk_bluetooth_get_link_policy, kdk_bluetooth_get_bus, kdk_bluetooth_get_scomtu, kdk_bluetooth_get_alcmtu, kdk_bluetooth_get_packettype, kdk_bluetooth_get_features - 获取蓝牙信息</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libkybluetooth.h&gt;
extern int** kdk_bluetooth_get_device_id();
extern char* kdk_bluetooth_get_manufacturer(int num);
extern char* kdk_bluetooth_get_dev_version(int num);
extern char* kdk_bluetooth_get_name(int id);
extern char* kdk_bluetooth_get_address(int id);
extern char* kdk_bluetooth_get_link_mode(int id);
extern char* kdk_bluetooth_get_link_policy(int id);
extern char* kdk_bluetooth_get_bus(int id);
extern char* kdk_bluetooth_get_scomtu(int id);
extern char* kdk_bluetooth_get_alcmtu(int id);
extern char* kdk_bluetooth_get_packettype(int id);
extern char* kdk_bluetooth_get_features(int id);
Link with -lkybluetooth.</code></pre><h2>Detailed Description</h2>
<p>This library contains bluetooth information.</p> <h2>RETURN VALUE</h2>
<p>The return value is generally specific to the individual function called.</p> <h2>CONFORMING TO</h2>
<p>These functions are as per the withdrawn POSIX.1e draft specification. The following functions are Linux extensions: <b>kdk_bluetooth_get_device_id</b>(), <b>kdk_bluetooth_get_manufacturer</b>(), <b>kdk_bluetooth_get_dev_version</b>(), <b>kdk_bluetooth_get_name</b>(), <b>kdk_bluetooth_get_address</b>(), <b>kdk_bluetooth_get_link_mode</b>(), <b>kdk_bluetooth_get_link_policy</b>(), <b>kdk_bluetooth_get_bus</b>(), <b>kdk_bluetooth_get_scomtu</b>(), <b>kdk_bluetooth_get_alcmtu</b>(), <b>kdk_bluetooth_get_packettype</b>() and <b>kdk_bluetooth_get_features</b>().</p> <h2>SEE ALSO</h2>
<p><b>kdk_bluetooth_get_device_id</b>(3), <b>kdk_bluetooth_get_manufacturer</b>(3), <b>kdk_bluetooth_get_dev_version</b>(3), <b>kdk_bluetooth_get_name</b>(3), <b>kdk_bluetooth_get_address</b>(3), <b>kdk_bluetooth_get_link_mode</b>(3), <b>kdk_bluetooth_get_link_policy</b>(3), <b>kdk_bluetooth_get_bus</b>(3), <b>kdk_bluetooth_get_scomtu</b>(3), <b>kdk_bluetooth_get_alcmtu</b>(3), <b>kdk_bluetooth_get_packettype</b>(3) and <b>kdk_bluetooth_get_features</b>(3).</p>
