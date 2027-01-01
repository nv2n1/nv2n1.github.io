---
title: "log4c_logging_event_t(3)"
name: "log4c_logging_event_t"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log4c_logging_event_t/"
description: "log4c_logging_event_t – logging event object"
---

<p>log4c_logging_event_t – logging event object</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;logging_event.h&gt;</code></pre><h2>Detailed Description</h2>
<p>logging event object</p>
<p>Attributes description:</p>

<ul> <li>evt_category category name.</li> <li>evt_priority priority of logging event.</li> <li>evt_msg The application supplied message of logging event.</li> <li>evt_buffer a pre allocated buffer to be used by layouts to format in a multi-thread environment.</li> <li>evt_rendered_msg The application supplied message after layout format.</li> <li>evt_timestamp The number of seconds elapsed since the epoch (1/1/1970 00:00:00 UTC) until logging event was created.</li> <li>evt_loc The event's location information</li>
</ul>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for log4c from the source code.</p>
