---
title: "cdist-type__systemd_unit(7)"
name: "cdist-type__systemd_unit"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__systemd_unit/"
description: "cdist-type__systemd_unit – Install a systemd unit"
---

<p>cdist-type__systemd_unit – Install a systemd unit</p> <h2>DESCRIPTION</h2>
<p>This type manages systemd units in <b>/etc/systemd/system/</b>. It can install, enable and start a systemd unit. This is particularly useful on systems which take advantage of systemd heavily (e.g., CoreOS). For more information about systemd units, see <a href="/docs/linux/man/5-systemd-unit/">SYSTEMD.UNIT</a>(5).</p> <h2>REQUIRED PARAMETERS</h2>
<p>None.</p> <h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>enablement-state</b></dt> 
<dd>'enabled', 'disabled' or 'masked', where:</dd>
</dl> <dl> 
<dt><b>enabled</b></dt> 
<dd>enables the unit</dd> 
<dt><b>disabled</b></dt> 
<dd>disables the unit</dd> 
<dt><b>masked</b></dt> 
<dd>masks the unit</dd>
</dl>
<dl> 
<dt><b>source</b></dt> 
<dd>Path to the config file. If source is '-' (dash), take what was written to stdin as the config file content.</dd> 
<dt><b>state</b></dt> 
<dd>'present' or 'absent', defaults to 'present' where:</dd>
</dl> <dl> 
<dt><b>present</b></dt> 
<dd>the unit (or its mask) is installed</dd> 
<dt><b>absent</b></dt> 
<dd>The unit is stopped, disabled and uninstalled. If the unit was masked, the mask is removed.</dd>
</dl>
<h2>BOOLEAN PARAMETERS</h2> <dl> 
<dt><b>restart</b></dt> 
<dd>Start the unit if it was inactive. Restart the unit if the unit file changed. Stop the unit if new <b>enablement-state</b> is <b>masked</b>.</dd>
</dl><h2>MESSAGES</h2>
<p>None.</p> <h2>EXAMPLES</h2> 
<pre># Installs, enables and starts foobar.service
__systemd_unit foobar.service \
    --source &quot;${__manifest}/files/foobar.service&quot; \
    --enablement-state enabled \
    --restart
# Disables the unit
__systemd_unit foobar.service --enablement-state disabled
# Stops, disables and uninstalls foobar.service
__systemd_unit foobar.service --state absent
</pre>
<h2>AUTHORS</h2>
<p>Ľubomír Kučera &lt;lubomir.kucera.jr at gmail.com&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2017 Ľubomír Kučera. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
