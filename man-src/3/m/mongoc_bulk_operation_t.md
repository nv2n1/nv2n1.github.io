---
title: "mongoc_bulk_operation_t(3)"
name: "mongoc_bulk_operation_t"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_bulk_operation_t/"
description: "Bulk Write Operations"
---

<p>Bulk Write Operations</p> <h2>SYNOPSIS</h2>
<pre><code>typedef struct _mongoc_bulk_operation_t mongoc_bulk_operation_t;</code></pre><h2>DESCRIPTION</h2>
<p>mongoc_bulk_operation_t provides an abstraction for submitting multiple write operations as a single batch.</p>
<p>After adding all of the write operations to the mongoc_bulk_operation_t, call mongoc_bulk_operation_execute() to execute the operation.</p>
<p><b>Warning:</b></p> <p>It is only valid to call mongoc_bulk_operation_execute() once. The <b>mongoc_bulk_operation_t</b> must be destroyed afterwards.</p><p><b>See also:</b></p> <pre>Bulk Write Operations &lt;https://www.mongodb.com/docs/languages/c/c-driver/current/libmongoc/guides/bulk/&gt;
mongoc_bulkwrite_t</pre>

<p><b>Note:</b></p> <p>If using MongoDB server 8.0+, prefer mongoc_bulkwrite_t over mongoc_bulk_operation_t to reduce network round trips.</p><p>mongoc_bulkwrite_t uses the <b>bulkWrite</b> server command introduced in MongoDB server 8.0. <b>bulkWrite</b> command supports insert, update, and delete operations in the same payload. <b>bulkWrite</b> supports use of multiple collection namespaces in the same payload.</p>
<p>mongoc_bulk_operation_t uses the <b>insert</b>, <b>update</b> and <b>delete</b> server commands available in all current MongoDB server versions. Write operations are grouped by type (insert, update, delete) and sent in separate commands. Only one collection may be specified per bulk write.</p>
<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
