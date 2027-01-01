---
title: "auparse_metrics(3)"
name: "auparse_metrics"
section: "3"
letter: "a"
url: "/docs/linux/man/3-auparse_metrics/"
description: "auparse_metrics – get some metrics about auparse"
---

<p>auparse_metrics – get some metrics about auparse</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;auparse.h&gt;</code></pre><p>char * auparse_metrics(const auparse_state_t *au);"</p><h2>DESCRIPTION</h2>
<p>auparse_metrics gets some basic information about auparse's internal state. It returns a character string ready to print. It returns the current limit for storing building events, the maximum events building or ready, and the number of ready events for processing. This information is only useful when the feed api is being used.</p>
 <h2>RETURN VALUE</h2>
<p>Returns a memory buffer of current metrics on success and NULL on error. The caller must free the string.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-auparse_feed/">auparse_feed</a></b>(3)</p>
 <h2>AUTHOR</h2>
<p>Steve Grubb</p>
