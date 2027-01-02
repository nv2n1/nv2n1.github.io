---
title: "cdist-type__uci_section(7)"
name: "cdist-type__uci_section"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__uci_section/"
description: "cdist-type__uci_section – Manage configuration sections in UCI"
---

<p>cdist-type__uci_section – Manage configuration sections in UCI</p> <h2>DESCRIPTION</h2>
<p>This cdist type can be used to replace whole configuration sections in OpenWrt's Unified Configuration Interface (UCI) system. It can be thought of as syntactic sugar for <b>cdist-type__uci</b>(7), as this type will generate the required <i>__uci</i> objects to make the section contain exactly the options specified using <b>--option</b>.</p>
<p>Since many default UCI sections are unnamed, this type allows to find the matching section by one of its options using the <b>--match</b> parameter.</p>
<p><b>NOTE:</b> Options already present on the target and not listed in <b>--option</b> or <b>--list</b> will be deleted.</p> <h2>REQUIRED PARAMETERS</h2>
<p>None.</p> <h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>list</b></dt> 
<dd>An option that is part of a list and should be present in the section (as part of a list). Lists with multiple options can be expressed by using the same <b>&lt;option&gt;</b> repeatedly. <p>The value to this parameter is a <b>&lt;option&gt;=&lt;value&gt;</b> string.</p> <p><b>&lt;value&gt;</b> does not need special quoting for UCI. The only requirement is that the value is passed to the type as a single shell argument.</p> </dd> 
<dt><b>match</b></dt> 
<dd>Allows to find a section to &quot;replace&quot; through one of its parameters. <p>The value to this parameter is a <b>&lt;option&gt;=&lt;value&gt;</b> string.</p> </dd> 
<dt><b>option</b></dt> 
<dd>An option that should be present in the section. This parameter can be used multiple times to specify multiple options. <p>The value to this parameter is a <b>&lt;option&gt;=&lt;value&gt;</b> string.</p> <p><b>&lt;value&gt;</b> does not need special quoting for UCI. The only requirement is that the value is passed to the type as a single shell argument.</p> </dd> 
<dt><b>state</b></dt> 
<dd><b>present</b> or <b>absent</b>, defaults to <b>present</b>.</dd> 
<dt><b>type</b></dt> 
<dd>The type of the section in the format: <b>&lt;config&gt;.&lt;section-type&gt;</b></dd>
</dl><h2>BOOLEAN PARAMETERS</h2>
<p>None.</p> <h2>EXAMPLES</h2> 
<pre># Configure the dropbear daemon
__uci_section dropbear --type dropbear.dropbear \
    --match Port=22 --option Port=22 \
    --option PasswordAuth=off \
    --option RootPasswordAuth=off
# Define a firewall zone comprised of lan and wlan networks
__uci_section firewall.internal --type firewall.zone \
    --option name='internal' \
    --list network='lan' \
    --list network='wlan' \
    --option input='ACCEPT' \
    --option output='ACCEPT' \
    --option forward='ACCEPT'
# Block SSH access from the guest network
__uci_section firewall.block_ssh_from_guest --type firewall.rule \
    --option name='Block-SSH-Access-from-Guest' \
    --option src='guest' \
    --option proto='tcp' \
    --option dest_port='22' \
    --option target='REJECT'
# Configure a Wi-Fi access point
__uci_section wireless.default_radio0 --type wireless.wifi-iface \
    --option device='radio0' \
    --option mode='ap' \
    --option network='wlan' \
    --option ssid='mywifi' \
    --option encryption=&quot;psk2' \
    --option key='hunter2'
</pre>
<h2>SEE ALSO</h2> <ul> <li>&lt;https://openwrt.org/docs/guide-user/base-system/uci&gt;</li> <li><b>cdist-type__uci</b>(7)</li>
</ul><h2>AUTHORS</h2>
<p>Dennis Camera &lt;&lt;dennis.camera@ssrq-sds-fds.ch&gt;&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2020 Dennis Camera. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
