---
title: "auparse_set_eoe_timeout(3)"
name: "auparse_set_eoe_timeout"
section: "3"
letter: "a"
url: "/docs/linux/man/3-auparse_set_eoe_timeout/"
description: "auparse_set_eoe_timeout – set the end of event timeout value"
---

<p>auparse_set_eoe_timeout – set the end of event timeout value</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;auparse.h&gt;</code></pre><p>int auparse_set_eoe_timeout(time_tnew_tmo);"</p><h2>DESCRIPTION</h2>
<p>auparse_set_eoe_timeout is used to set the end of event timeout value (seconds). The value should be a positive integer. If this function is called, it overrides any setting in /etc/auditd.conf. The function should be called after the <i>auparse_init()</i> function call.</p>
<p>For details on the timeout, see the <b>end_of_event_timeout</b> configuration item description in <i><a href="/docs/linux/man/5-auditd-conf/">auditd.conf</a>(5)</i>.</p>
 <h2>RETURN VALUE</h2>
<p>Returns -1 if an error occurs; otherwise, 0 for success.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-auparse_init/">auparse_init</a></b>(3). <b>auditd.conf</b>(8).</p>
 <h2>AUTHOR</h2>
<p>Steve Grubb</p>
