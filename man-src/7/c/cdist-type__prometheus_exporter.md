---
title: "cdist-type__prometheus_exporter(7)"
name: "cdist-type__prometheus_exporter"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__prometheus_exporter/"
description: "cdist-type__prometheus_exporter – install some Prometheus exporters"
---

<p>cdist-type__prometheus_exporter – install some Prometheus exporters</p> <h2>DESCRIPTION</h2>
<p>Install and configure some exporters to be used by the Prometheus monitoring system (&lt;https://prometheus.io/&gt;).</p>
<p>This type creates a daemontools-compatible service directory under /service/$__object_id. Daemontools (or something compatible) must be installed (in particular, the command <i>svc</i> must be executable).</p>
<p>This type installs and builds the latest version from git, using go get. A recent version of golang as well as build tools (make, g++, etc.) must be available.</p>
<p>Currently supported exporters:</p> <ul> <li>node</li> <li>blackbox</li> <li>ceph</li>
</ul><h2>REQUIRED PARAMETERS</h2>
<p>None</p> <h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>exporter</b></dt> 
<dd>Which exporter to install and configure. Default: $__object_id. Currently supported: node, blackbox, ceph.</dd>
</dl><h2>BOOLEAN PARAMETERS</h2> <dl> 
<dt><b>add-consul-service</b></dt> 
<dd>Add this exporter as a Consul service for automatic service discovery.</dd>
</dl><h2>EXAMPLES</h2> 
<pre>__daemontools
__golang_from_vendor --version 1.9  # required for prometheus and many exporters
require=&quot;__daemontools __golang_from_vendor&quot; __prometheus_exporter node
</pre>
<h2>SEE ALSO</h2>
<p><b>cdist-type__daemontools</b>(7), <b>cdist-type__golang_from_vendor</b>(7), <b>cdist-type__prometheus_server</b>(7), Prometheus documentation: &lt;https://prometheus.io/docs/introduction/overview/&gt;</p> <h2>AUTHORS</h2>
<p>Kamila Součková &lt;&lt;kamila--@--ksp.sk&gt;&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2017 Kamila Součková. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
