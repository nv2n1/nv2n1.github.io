---
title: "mongoc_apm_set_server_opening_cb(3)"
name: "mongoc_apm_set_server_opening_cb"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_apm_set_server_opening_cb/"
description: "mongoc_apm_set_server_opening_cb – Receive an event notification whenever the driver adds a mongoc_server_description_t for a new server it was not monitoring before."
---

<pre><code>typedef void (*mongoc_apm_server_opening_cb_t) (
   const mongoc_apm_server_opening_t *event);
void
mongoc_apm_set_server_opening_cb (mongoc_apm_callbacks_t *callbacks,
                                  mongoc_apm_server_opening_cb_t cb);</code></pre><p>Receive an event notification whenever the driver adds a mongoc_server_description_t for a new server it was not monitoring before.</p><h2>PARAMETERS</h2> <ul> <li><b>callbacks</b>: A mongoc_apm_callbacks_t.</li> <li><b>cb</b>: A function to call with a mongoc_apm_server_opening_t whenever the driver adds a mongoc_server_description_t for a new server it was not monitoring before.</li>
</ul><p><b>See also:</b></p> <pre>Introduction to Application Performance Monitoring</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
