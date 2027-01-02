---
title: "wslay_event_want_read(3)"
name: "wslay_event_want_read"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wslay_event_want_read/"
description: "wslay_event_want_read – Tell whether the library wants to read more data"
---

<p>wslay_event_want_read – Tell whether the library wants to read more data</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wslay/wslay.h&gt;</code></pre><dl> 
<dt><b>int wslay_event_want_read(wslay_event_context_ptr ctx)</b></dt> 

</dl><h2>DESCRIPTION</h2>
<p><b>wslay_event_want_read()</b> is used to know whether the library want to read more data from peer.</p>
<p>This is useful to decide whether to wait for read event in I/O event notification functions such as <b><a href="/docs/linux/man/2-select/">select</a>(2)</b> and <b><a href="/docs/linux/man/2-poll/">poll</a>(2)</b>.</p> <h2>RETURN VALUE</h2>
<p><b>wslay_event_want_read()</b> returns 1 if the library want to read more data from peer, or returns 0.</p> <h2>SEE ALSO</h2>
<p><b>wslay_event_want_write()</b>, <b>wslay_event_shutdown_read()</b>, <b>wslay_event_get_read_enabled()</b></p> <h2>Author</h2>
<p>Tatsuhiro Tsujikawa</p> <h2>Copyright</h2>
<p>2012, 2015, Tatsuhiro Tsujikawa</p>
