---
title: "loc_database_lookup(3)"
name: "loc_database_lookup"
section: "3"
letter: "l"
url: "/docs/linux/man/3-loc_database_lookup/"
description: "loc_database_lookup – Lookup a network from the database"
---

<p>loc_database_lookup – Lookup a network from the database</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libloc/database.h&gt;
int loc_database_lookup(struct loc_database* db, const struct in6_addr* address, struct loc_network** network);
int loc_database_lookup_from_string(struct loc_database* db, const char* string, struct loc_network** network);</code></pre><h2>DESCRIPTION</h2>
<p>The lookup functions try finding a network in the database.</p>
<p><i>loc_database_lookup</i> takes the IP address as <i>struct in6_addr</i> format which can either be a regular IPv6 address or a mapped IPv4 address.</p>
<p><i>loc_database_lookup_string</i> takes the IP address as string and will parse it automatically.</p> <h2>RETURN VALUE</h2>
<p>On success, zero is returned. Otherwise non-zero is being returned and <i>errno</i> is set accordingly.</p> <h2>SEE ALSO</h2>
<p><b>libloc</b>(3)</p> <h2>AUTHORS</h2>
<p>Michael Tremer</p>
