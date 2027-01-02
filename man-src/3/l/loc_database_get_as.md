---
title: "loc_database_get_as(3)"
name: "loc_database_get_as"
section: "3"
letter: "l"
url: "/docs/linux/man/3-loc_database_get_as/"
description: "loc_database_get_as – Fetch an AS from the database"
---

<p>loc_database_get_as – Fetch an AS from the database</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libloc/database.h&gt;
int loc_database_get_as(struct loc_database* db, struct loc_as** as, uint32_t number);</code></pre><h2>DESCRIPTION</h2>
<p>This function retrieves an Autonomous System with the matching <i>number</i> from the database and stores it in <i>as</i>.</p> <h2>RETURN VALUE</h2>
<p>On success, zero is returned. Otherwise non-zero is being returned and <i>errno</i> is set accordingly.</p> <h2>SEE ALSO</h2>
<p><b>libloc</b>(3)</p> <h2>AUTHORS</h2>
<p>Michael Tremer</p>
