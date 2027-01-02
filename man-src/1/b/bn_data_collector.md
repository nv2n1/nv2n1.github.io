---
title: "bn_data_collector(1)"
name: "bn_data_collector"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bn_data_collector/"
description: "bn_data_collector – program to collect data from MQTT"
---

<p>bn_data_collector – program to collect data from MQTT</p> <h2>SYNOPSIS</h2>
<p>bn_data_collector [--data-dirpath DATA_DIRPATH] [--broker-ip BROKER_IP] [--broker-port BROKER_PORT] [--topic-config TOPIC_CONFIG]</p><p>bn_data_collector [{-h | --help}]</p><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>bn_data_collector</b> command.</p>
<p>This manual page was written for the Debian distribution because the original program does not have a manual page.</p>
<p><b>bn_data_collector</b> is a program that collects data from MQTT.</p> <h2>OPTIONS</h2>
<p>The program follows the usual GNU command line syntax, with long options starting with two dashes (`-'). A summary of options is included below.</p>
<p><b>--data-dirpath </b><b></b><i>DATA_DIRPATH</i></p>
<p>Dirpath where to store collected data.</p>
<p><b>--broker-ip </b><b></b><i>BROKER_IP</i></p>
<p>MQTT broker IP.</p>
<p><b>--broker-port </b><b></b><i>BROKER_PORT</i></p>
<p>MQTT broker port.</p>
<p><b>--topic-config </b><b></b><i>TOPIC_CONFIG</i></p>
<p>Path of the MQTT topic subscription JSON.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Show summary of options.</p> <h2>BUGS</h2>
<p>The upstreams BTS can be found at <b>https://github.com/DT42/BerryNet/issues</b>.</p> <h2>SEE ALSO</h2>
<p><b>bn_darknet</b>(1), <b>bn_camera</b>(1), <b>bn_dashboard</b>(1)</p> <h2>AUTHOR</h2>
<p><b>Ying-Chun Liu</b> &lt;paulliu@debian.org&gt;</p>
<p>Wrote this manpage for the Debian system.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2018 Ying-Chun Liu (PaulLiu) <br/>
</p>
<p>This manual page was written for the Debian system (and may be used by others).</p>
<p>Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 3 or (at your option) any later version published by the Free Software Foundation.</p>
<p>On Debian systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL-3.</p>
