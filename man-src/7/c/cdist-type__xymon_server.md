---
title: "cdist-type__xymon_server(7)"
name: "cdist-type__xymon_server"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__xymon_server/"
description: "cdist-type__xymon_server – Install a Xymon server"
---

<p>cdist-type__xymon_server – Install a Xymon server</p> <h2>DESCRIPTION</h2>
<p>This cdist type installs a Xymon (&lt;https://www.xymon.com/&gt;) server and (optional) required helper packages.</p>
<p>This includes the Xymon client as a dependency, so NO NEED to install <i>__xymon_client</i> separately.</p>
<p>To access the webinterface a webserver is required. The cdist-type <i>__xymon_apache</i> can be used to install and configure the apache webserver for the use with Xymon.</p>
<p>Further and day-to-day configuration of Xymon can either be done manually in <i>/etc/xymon/</i> or the directory can be deployed and managed by <i>__xymon_config</i>.</p> <h2>REQUIRED PARAMETERS</h2>
<p>None.</p> <h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>state</b></dt> 
<dd>'present', 'absent', defaults to 'present'. If '--install_helpers' is specified for 'absent' the helper packages will be un-installed.</dd>
</dl><h2>BOOLEAN PARAMETERS</h2> <dl> 
<dt><b>install_helpers</b></dt> 
<dd>Install helper packages used by Xymon (fping, heirloom-mailx, traceroute, ntpdate).</dd>
</dl><h2>EXAMPLES</h2> 
<pre># minmal
__xymon_server
# the same
__xymon_server --state present
# also install helper packages:
__xymon_server --install_helpers
# examples to give a more complete picture: __xymon_server installed on
# `xymon.example.com` w/ IP 192.168.1.1:
#
# install webserver and grant 2 private subnets access to the webinterface:
__xymon_apache --ipacl &quot;192.168.0.0/16 10.0.0.0/8&quot;
# deploy server-configuration with __xymon_config:
__xymon_config --confdir=xymon.example.com
# install xymon-client on other machines (not needed on the server):
__xymon_client --servers &quot;192.168.1.1&quot;
</pre>
<h2>SEE ALSO</h2>
<p><b>cdist__xymon_apache</b>(7), <b>cdist__xymon_config</b>(7), <b>cdist__xymon_client</b>(7), <b>xymon</b>(7)</p> <h2>AUTHORS</h2>
<p>Thomas Eckert &lt;&lt;tom--@--it-eckert.de&gt;&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2018-2019 Thomas Eckert. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
