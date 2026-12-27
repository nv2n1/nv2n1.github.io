---

title: "globus_uuid_create(3)"
name: "globus_uuid_create"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_uuid_create/"
description: "globus_uuid.h – Globus UUID Generator."
---

<p>globus_uuid.h – Globus UUID Generator.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include 'globus_common_include.h'
#include 'globus_libc.h'</code></pre><h3>Functions</h3><p>int globus_uuid_create (globus_uuid_t *uuid) Create UUID</p><p>Creates a time based, Leach-Salz variant uuid, using the mac address when available. " int globus_uuid_import (globus_uuid_t *uuid, const char *str) Import a UUID</p><p>Import a string in the text UUID format into a globus_uuid_t value. " int globus_uuid_fields (globus_uuid_t *uuid, globus_uuid_fields_t *uuid_fields) Extract fields from UUID</p><p>Copy the fields from uuid to uuid_fields in host byte order. "</p><h2>Detailed Description</h2>
<p>Globus UUID Generator.</p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_common from the source code.</p>
