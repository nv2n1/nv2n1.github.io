---
title: "mongoc_host_list_t(3)"
name: "mongoc_host_list_t"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_host_list_t/"
description: "mongoc_host_list_t – The host and port of a MongoDB server."
---

<pre><code>typedef struct {
   mongoc_host_list_t *next;
   char host[BSON_HOST_NAME_MAX + 1];
   char host_and_port[BSON_HOST_NAME_MAX + 7];
   uint16_t port;
   int family;
   void *padding[4];
} mongoc_host_list_t;</code></pre><h2>DESCRIPTION</h2>
<p>The host and port of a MongoDB server. Can be part of a linked list: for example the return value of mongoc_uri_get_hosts() when multiple hosts are provided in the MongoDB URI.</p>
<p><b>See also:</b></p> <pre>mongoc_uri_get_hosts() and mongoc_cursor_get_host().</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
