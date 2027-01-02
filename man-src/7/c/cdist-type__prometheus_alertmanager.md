---
title: "cdist-type__prometheus_alertmanager(7)"
name: "cdist-type__prometheus_alertmanager"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__prometheus_alertmanager/"
description: "cdist-type__prometheus_alertmanager – install Alertmanager"
---

<p>cdist-type__prometheus_alertmanager – install Alertmanager</p> <h2>DESCRIPTION</h2>
<p>Install and configure Prometheus Alertmanager (&lt;https://prometheus.io/docs/alerting/alertmanager/&gt;).</p>
<p>Note that due to significant differences between Prometheus 1.x and 2.x, only 2.x is supported. It is your responsibility to make sure that your package manager installs 2.x. (On Devuan Ascii, the parameter <i>--install-from-backports</i> helps.)</p> <h2>REQUIRED PARAMETERS</h2> <dl> 
<dt><b>config</b></dt> 
<dd>Alertmanager configuration file. It will be saved as /etc/alertmanager/alertmanager.yml on the target.</dd>
</dl><h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>storage-path</b></dt> 
<dd>Where to put data. Default: /data/alertmanager. (Directory will be created if needed.)</dd> 
<dt><b>retention-days</b></dt> 
<dd>How long to retain data. Default: 90 days.</dd>
</dl><h2>BOOLEAN PARAMETERS</h2> <dl> 
<dt><b>install-from-backports</b></dt> 
<dd>Valid on Devuan only. Will enable the backports apt source and install the package from there. Useful for getting a newer version.</dd>
</dl><h2>EXAMPLES</h2> 
<pre>__prometheus_alertmanager \
    --install-from-backports \
    --config &quot;$__manifest/files/alertmanager.yml&quot; \
    --storage-path /data/alertmanager
</pre>
<h2>SEE ALSO</h2>
<p><b>cdist-type__prometheus_server</b>(7), <b>cdist-type__grafana_dashboard</b>(7), Prometheus alerting documentation: &lt;https://prometheus.io/docs/alerting/overview/&gt;</p> <h2>AUTHORS</h2>
<p>Kamila Součková &lt;&lt;kamila--@--ksp.sk&gt;&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2018 Kamila Součková. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
