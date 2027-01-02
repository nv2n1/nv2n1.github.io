---
title: "wslay_event_config_set_callbacks(3)"
name: "wslay_event_config_set_callbacks"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wslay_event_config_set_callbacks/"
description: "wslay_event_config_set_callbacks – Set callback functions"
---

<p>wslay_event_config_set_callbacks – Set callback functions</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wslay/wslay.h&gt;</code></pre><dl> 
<dt><b>void wslay_event_config_set_callbacks(wslay_event_context_ptr ctx, const struct wslay_event_callbacks *callbacks)</b></dt> 

</dl><h2>DESCRIPTION</h2>
<p><b>wslay_event_config_set_callbacks()</b> sets callbacks to <i>ctx</i>. The callbacks previously set by this function or <b>wslay_event_context_server_init()</b> or <b>wslay_event_context_client_init()</b> are replaced with <i>callbacks</i>.</p> <h2>SEE ALSO</h2>
<p><b>wslay_event_context_server_init()</b>, <b>wslay_event_context_client_init()</b></p> <h2>Author</h2>
<p>Tatsuhiro Tsujikawa</p> <h2>Copyright</h2>
<p>2012, 2015, Tatsuhiro Tsujikawa</p>
