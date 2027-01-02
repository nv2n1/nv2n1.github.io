---
title: "s3d_net_check(3)"
name: "s3d_net_check"
section: "3"
letter: "s"
url: "/docs/linux/man/3-s3d_net_check/"
description: "s3d_net_check – get events from server"
---

<p>s3d_net_check – get events from server</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;s3d.h&gt;
int s3d_net_check(void);</code></pre><h2>DESCRIPTION</h2>
<p>This functions is for programs which do not employ a mainloop, hence they need to check for new events on their own. Programs like these must make sure to call this function from time to time to convince the server that they did not freeze or bail out.</p> <h2>AUTHOR</h2>
<p><b>Simon Wunderlich</b></p>
<p>Author of s3d</p>
