---
title: "loc_set_log_priority(3)"
name: "loc_set_log_priority"
section: "3"
letter: "l"
url: "/docs/linux/man/3-loc_set_log_priority/"
description: "loc_set_log_priority – Sets the log level of a libloc context"
---

<p>loc_set_log_priority – Sets the log level of a libloc context</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libloc/libloc.h&gt;
void loc_set_log_priority(struct loc_ctx* ctx, int priority)</code></pre><h2>DESCRIPTION</h2>
<p>Sets the log priority of the given context. See loc_get_log_priority(3) for more details.</p> <h2>SEE ALSO</h2>
<p><b>libloc</b>(3) link:loc_set_log_fn(3)</p> <h2>AUTHORS</h2>
<p>Michael Tremer</p>
