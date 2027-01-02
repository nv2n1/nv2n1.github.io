---
title: "loc_get_log_priority(3)"
name: "loc_get_log_priority"
section: "3"
letter: "l"
url: "/docs/linux/man/3-loc_get_log_priority/"
description: "loc_get_log_priority – Fetches the log level of a libloc context"
---

<p>loc_get_log_priority – Fetches the log level of a libloc context</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libloc/libloc.h&gt;
int loc_get_log_priority(struct loc_ctx* ctx);</code></pre><h2>DESCRIPTION</h2>
<p>Returns the log priority of the given context.</p>
<p>The returned integer is a valid syslog log level as defined in <a href="/docs/linux/man/3-syslog/">syslog</a>(3).</p>
<p>The default value is LOG_ERR.</p> <h2>SEE ALSO</h2>
<p><b>libloc</b>(3)</p> <h2>AUTHORS</h2>
<p>Michael Tremer</p>
