---
title: "mongoc_apm_callbacks_t(3)"
name: "mongoc_apm_callbacks_t"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_apm_callbacks_t/"
description: "Notification callbacks"
---

<p>Notification callbacks</p> <h2>SYNOPSIS</h2>
<p>Used to receive notification of events, such as when a MongoDB command begins, succeeds, or fails.</p><p>Create a mongoc_apm_callbacks_t with mongoc_apm_callbacks_new(), set callbacks on it, then pass it to mongoc_client_set_apm_callbacks() or mongoc_client_pool_set_apm_callbacks().</p><p>See also:</p><pre><code>Introduction to Application Performance Monitoring</code></pre><h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
