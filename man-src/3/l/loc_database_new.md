---
title: "loc_database_new(3)"
name: "loc_database_new"
section: "3"
letter: "l"
url: "/docs/linux/man/3-loc_database_new/"
description: "loc_database_new – Create a new libloc context"
---

<p>loc_database_new – Create a new libloc context</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libloc/libloc.h&gt;
#include &lt;libloc/database.h&gt;
struct loc_database;
int loc_database_new(struct loc_ctx* ctx, struct loc_database** database, FILE* f);</code></pre><p>Reference Counting:</p><pre><code>struct loc_database* loc_database_ref(struct loc_database* db);
struct loc_database* loc_database_unref(struct loc_database* db);</code></pre><p>Access some data:</p><pre><code>time_t loc_database_created_at(struct loc_database* db);
const char* loc_database_get_vendor(struct loc_database* db);
const char* loc_database_get_description(struct loc_database* db);
const char* loc_database_get_license(struct loc_database* db);</code></pre><h2>DESCRIPTION</h2>
<p>loc_database_new() opens a new database from the given file descriptor. The file descriptor can be closed after this operation because the function is creating its own copy.</p>
<p>If the database could be opened successfully, zero is returned. Otherwise a non-zero return code will indicate an error and errno will be set appropriately.</p>
<p>Various meta-data about the database can be retrieved with loc_database_created_at(), loc_database_get_vendor(), loc_database_get_description(), and loc_database_get_license().</p> <h2>SEE ALSO</h2>
<p><b>libloc</b>(3)</p> <h2>AUTHORS</h2>
<p>Michael Tremer</p>
