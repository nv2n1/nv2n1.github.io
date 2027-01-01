---
title: "al_register_trace_handler(3)"
name: "al_register_trace_handler"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_register_trace_handler/"
description: "al_register_trace_handler – Allegro 5 API"
---

<p>al_register_trace_handler – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
void al_register_trace_handler(void (*handler)(char const *))
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Register a callback which is called whenever Allegro writes something to its log files. The default logging to allegro.log is disabled while this callback is active. Pass NULL to revert to the default logging.</p>
<p>This function may be called prior to al_install_system.</p>
<p>See the example allegro5.cfg for documentation on how to configure the used debug channels, logging levels and trace format.</p> <h2>SINCE</h2>
<p>5.1.5</p>
