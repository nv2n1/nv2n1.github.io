---
title: "ts_config(3)"
name: "ts_config"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ts_config/"
description: "ts_config, ts_reconfig – read tslib's configuration"
---

<p>ts_config, ts_reconfig – read tslib's configuration</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tslib.h&gt;
int ts_config(struct tsdev *dev);
int ts_reconfig(struct tsdev *dev);</code></pre><h2>DESCRIPTION</h2>
<p><b>ts_config</b>() loads and initialises all modules configured in the tslib configuration file <b>TSLIB_CONFFILE</b> , see ts.conf (5). <b>ts_reconfig</b>() re-runs ts_config and updates the configuration if the configuration file has changed.</p>
 <h2>RETURN VALUE</h2>
<p>Zero is returned on success. A negative value is returned in case of an error.</p>
 <h2>SEE ALSO</h2>
<p><b>ts_read</b>(3), <b>ts_open</b>(3), <b>ts_setup</b>(3), <b>ts_close</b>(3), <b>ts.conf</b>(5)</p>
