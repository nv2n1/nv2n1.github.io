---
title: "loc_database_get_country(3)"
name: "loc_database_get_country"
section: "3"
letter: "l"
url: "/docs/linux/man/3-loc_database_get_country/"
description: "loc_database_get_country – Fetch country information from the database"
---

<p>loc_database_get_country – Fetch country information from the database</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libloc/database.h&gt;
int loc_database_get_country(struct loc_database* db, struct loc_country** country, const char* code);</code></pre><h2>DESCRIPTION</h2>
<p>This function fetches information about the country with the matching <i>code</i>.</p> <h2>RETURN VALUE</h2>
<p>On success, zero is returned. Otherwise non-zero is being returned and <i>errno</i> is set accordingly.</p> <h2>SEE ALSO</h2>
<p><b>libloc</b>(3)</p> <h2>AUTHORS</h2>
<p>Michael Tremer</p>
