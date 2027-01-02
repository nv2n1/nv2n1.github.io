---
title: "cdist-type__uci(7)"
name: "cdist-type__uci"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__uci/"
description: "cdist-type__uci – Manage configuration values in UCI"
---

<p>cdist-type__uci – Manage configuration values in UCI</p> <h2>DESCRIPTION</h2>
<p>This cdist type can be used to alter configuration options in OpenWrt's Unified Configuration Interface (UCI) system.</p> <h2>REQUIRED PARAMETERS</h2> <dl> 
<dt><b>value</b></dt> 
<dd>The value to be set. Can be used multiple times. This parameter is ignored if <b>--state</b> is <b>absent</b>. <p>Due to the way cdist handles arguments, values <b>must not</b> contain newline characters.</p> <p>Values do not need special quoting for UCI. The only requirement is that the value is passed to the type as a single shell argument.</p> </dd>
</dl><h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>state</b></dt> 
<dd><b>present</b> or <b>absent</b>, defaults to <b>present</b>.</dd> 
<dt><b>type</b></dt> 
<dd>If the type should generate an option or a list. One of: <b>option</b> or <b>list</b>. Defaults to auto-detect based on the number of <b>--value</b> parameters.</dd>
</dl><h2>BOOLEAN PARAMETERS</h2>
<p>None.</p> <h2>EXAMPLES</h2> 
<pre># Set the system hostname
__uci system.@system[0].hostname --value 'OpenWrt'
# Set DHCP option 252: tell DHCP clients to not ask for proxy information.
__uci dhcp.lan.dhcp_option --type list --value '252,&quot;\n&quot;'
# Enable NTP and NTPd (each is applied individually)
__uci system.ntp.enabled --value 1
__uci system.ntp.enable_server --value 1
__uci system.ntp.server --type list \
    --value '0.openwrt.pool.ntp.org' \
    --value '1.openwrt.pool.ntp.org' \
    --value '2.openwrt.pool.ntp.org' \
    --value '3.openwrt.pool.ntp.org'
</pre>
<h2>SEE ALSO</h2> <dl> 
<dt>•</dt> 
<dd>&lt;https://openwrt.org/docs/guide-user/base-system/uci&gt;</dd>
</dl><h2>AUTHORS</h2>
<p>Dennis Camera &lt;&lt;dennis.camera@ssrq-sds-fds.ch&gt;&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2020 Dennis Camera. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
