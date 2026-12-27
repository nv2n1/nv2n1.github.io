---
title: "mongoc_topology_description_t(3)"
name: "mongoc_topology_description_t"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_topology_description_t/"
description: "Status of MongoDB Servers"
---

<p>Status of MongoDB Servers</p> <h2>SYNOPSIS</h2>
<pre><code>typedef struct _mongoc_topology_description_t mongoc_topology_description_t;</code></pre><p>mongoc_topology_description_t is an opaque type representing the driver's knowledge of the MongoDB server or servers it is connected to. Its API conforms to the SDAM Monitoring Specification &lt;https://github.com/mongodb/specifications/blob/master/source/server-discovery-and-monitoring/server-discovery-and-monitoring.md&gt;.</p><p>Applications receive a temporary reference to a mongoc_topology_description_t as a parameter to an SDAM Monitoring callback that must not be destroyed. See Introduction to Application Performance Monitoring.</p><h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
