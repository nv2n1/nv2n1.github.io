---

title: "globus_uuid_import(3)"
name: "globus_uuid_import"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_uuid_import/"
description: "globus_uuid – Globus UUID Generator"
---

<p>globus_uuid – Globus UUID Generator</p>
<p> <br/> - UUID Generator.</p>
 <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>int globus_uuid_create (globus_uuid_t *uuid) Create UUID</p><p>Creates a time based, Leach-Salz variant uuid, using the mac address when available. " int globus_uuid_import (globus_uuid_t *uuid, const char *str) Import a UUID</p><p>Import a string in the text UUID format into a globus_uuid_t value. " int globus_uuid_fields (globus_uuid_t *uuid, globus_uuid_fields_t *uuid_fields) Extract fields from UUID</p><p>Copy the fields from uuid to uuid_fields in host byte order. "</p><h2>Detailed Description</h2>
<p>UUID Generator.</p>

 <h2>Function Documentation</h2> <h3>int globus_uuid_fields (globus_uuid_t * uuid, globus_uuid_fields_t * uuid_fields)</h3>
<p>Extract fields from UUID</p>

<p>Copy the fields from uuid to uuid_fields in host byte order.</p>
<p><b>Parameters</b></p>
<p><i>uuid</i> Pointer to a uuid.
<br/>
<i>uuid_fields</i> Pointer to uuid fields.</p> <h3>int globus_uuid_import (globus_uuid_t * uuid, const char * str)</h3>
<p>Import a UUID</p>

<p>Import a string in the text UUID format into a globus_uuid_t value.</p>
<p><b>Parameters</b></p>
<p><i>uuid</i> UUID to modify
<br/>
<i>str</i> A string at least GLOBUS_UUID_TEXTLEN long and be in the format like 1b4e28ba-2fa1-11d2-883f-b9a761bde3fb</p>
<p>1b4e28ba-2fa1-11d2-883f-b9a761bde3fb 012345678901234567890123456789012345 0 1 2 3</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_common from the source code.</p>
