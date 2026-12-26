---
title: "mongoc_init(3)"
name: "mongoc_init"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_init/"
description: "mongoc_init – Initialize the MongoDB C Driver by calling mongoc_init() exactly once at the beginning of your program."
---

<pre><code>void
mongoc_init (void);</code></pre><h2>DESCRIPTION</h2>
<p>Initialize the MongoDB C Driver by calling mongoc_init() exactly once at the beginning of your program. It is responsible for initializing global state such as process counters, SSL, and threading primitives.</p>
<p>Exception to this is <b>mongoc_log_set_handler()</b>, which should be called before <b>mongoc_init()</b> or some log traces would not use your log handling function. See Custom Log Handlers &lt;#custom-log-handlers&gt; for a detailed example.</p>
<p>Call mongoc_cleanup() exactly once at the end of your program to release all memory and other resources allocated by the driver. You must not call any other MongoDB C Driver functions after mongoc_cleanup(). Note that mongoc_init() does <b>not</b> reinitialize the driver after mongoc_cleanup().</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
