---
title: "mongoc_read_mode_t(3)"
name: "mongoc_read_mode_t"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_read_mode_t/"
description: "Read Preference Modes"
---

<p>Read Preference Modes</p> <h2>SYNOPSIS</h2>
<pre><code>typedef enum {
   MONGOC_READ_PRIMARY = (1 &lt;&lt; 0),
   MONGOC_READ_SECONDARY = (1 &lt;&lt; 1),
   MONGOC_READ_PRIMARY_PREFERRED = (1 &lt;&lt; 2) | MONGOC_READ_PRIMARY,
   MONGOC_READ_SECONDARY_PREFERRED = (1 &lt;&lt; 2) | MONGOC_READ_SECONDARY,
   MONGOC_READ_NEAREST = (1 &lt;&lt; 3) | MONGOC_READ_SECONDARY,
} mongoc_read_mode_t;</code></pre><h2>DESCRIPTION</h2>
<p>This enum describes how reads should be dispatched. The default is MONGOC_READ_PRIMARY.</p>
<p>Please see the MongoDB website for a description of Read Preferences &lt;https://www.mongodb.com/docs/manual/core/read-preference/&gt;.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
