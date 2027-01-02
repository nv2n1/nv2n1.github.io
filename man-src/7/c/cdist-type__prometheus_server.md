---
title: "cdist-type__prometheus_server(7)"
name: "cdist-type__prometheus_server"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__prometheus_server/"
description: "cdist-type__prometheus_server – install Prometheus"
---

<p>cdist-type__prometheus_server – install Prometheus</p> <h2>DESCRIPTION</h2>
<p>Install and configure Prometheus (&lt;https://prometheus.io/&gt;).</p>
<p>Note that due to significant differences between Prometheus 1.x and 2.x, only 2.x is supported. It is your responsibility to make sure that your package manager installs 2.x. (On Devuan Ascii, the parameter <i>--install-from-backports</i> helps.)</p> <h2>REQUIRED PARAMETERS</h2> <dl> 
<dt><b>config</b></dt> 
<dd>Prometheus configuration file. It will be saved as /etc/prometheus/prometheus.yml on the target.</dd>
</dl><h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>retention-days</b></dt> 
<dd>How long to keep data. Default: 30</dd> 
<dt><b>rule-files</b></dt> 
<dd>Path to rule files. They will be installed under /etc/prometheus/&lt;filename&gt;. You need to include <i>rule_files: [/etc/prometheus/&lt;your-pattern&gt;]</i> in the config file if you use this.</dd> 
<dt><b>storage-path</b></dt> 
<dd>Where to put data. Default: /data/prometheus. (Directory will be created if needed.)</dd>
</dl><h2>BOOLEAN PARAMETERS</h2> <dl> 
<dt><b>install-from-backports</b></dt> 
<dd>Valid on Devuan only. Will enable the backports apt source and install the package from there. Useful for getting a newer version.</dd>
</dl><h2>EXAMPLES</h2> 
<pre>PROMPORT=9090
ALERTPORT=9093
__prometheus_server \
    --install-from-backports \
    --config &quot;$__manifest/files/prometheus.yml&quot; \
    --retention-days 14 \
    --storage-path /data/prometheus \
    --rule-files &quot;$__manifest/files/*.rules&quot;
</pre>
<h2>SEE ALSO</h2>
<p><b>cdist-type__prometheus_alertmanager</b>(7), <b>cdist-type__grafana_dashboard</b>(7), Prometheus documentation: &lt;https://prometheus.io/docs/introduction/overview/&gt;</p> <h2>AUTHORS</h2>
<p>Kamila Součková &lt;&lt;kamila--@--ksp.sk&gt;&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2018 Kamila Součková. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
