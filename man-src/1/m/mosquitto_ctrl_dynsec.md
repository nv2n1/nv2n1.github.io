---
title: "mosquitto_ctrl_dynsec(1)"
name: "mosquitto_ctrl_dynsec"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mosquitto_ctrl_dynsec/"
description: "mosquitto_ctrl_dynsec – mosquitto_ctrl module for controlling the Mosquitto Dynamic Security plugin."
---

<p>mosquitto_ctrl_dynsec – mosquitto_ctrl module for controlling the Mosquitto Dynamic Security plugin.</p> <h2>SYNOPSIS</h2>
<pre><code>mosquitto_ctrl [connection-options] dynsec dynsec-command [command-options]</code></pre><h2>DESCRIPTION</h2>
<p>This page describes the <b>dynsec</b> module for <b>mosquitto_ctrl</b>(1). See the mosquitto_ctrl man page for details of the options for connecting to remote brokers, in particular since this module works with authentication and access control, it is crucial that secure encrypted connections are used.</p> <h2>COMMANDS</h2> <h3>Configuration file initialisation</h3>

<p>•mosquitto_ctrl dynsec init config-filename admin-user [admin-password]</p> <h2>BUGS</h2>
<p><b>mosquitto</b> bug information can be found at <b>https://github.com/eclipse-mosquitto/mosquitto/issues</b></p> <h2>SEE ALSO</h2>
<p><b>mosquitto</b>(7), <b><a href="/docs/linux/man/7-mqtt/">mqtt</a></b>(7), <b>mosquitto_rr</b>(1), <b><a href="/docs/linux/man/1-mosquitto_pub/">mosquitto_pub</a></b>(1), <b><a href="/docs/linux/man/1-mosquitto_sub/">mosquitto_sub</a></b>(1), <b><a href="/docs/linux/man/8-mosquitto/">mosquitto</a></b>(8), <b><a href="/docs/linux/man/3-libmosquitto/">libmosquitto</a></b>(3), <b><a href="/docs/linux/man/7-mosquitto-tls/">mosquitto-tls</a></b>(7)</p> <h2>AUTHOR</h2>
<p>Roger Light &lt;roger@atchoo.org&gt;</p>
