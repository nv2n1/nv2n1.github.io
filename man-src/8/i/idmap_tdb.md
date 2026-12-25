---
title: "idmap_tdb(8)"
name: "idmap_tdb"
section: "8"
letter: "i"
url: "/docs/linux/man/8-idmap_tdb/"
description: "idmap_tdb – Samba's idmap_tdb Backend for Winbind"
---

<p>idmap_tdb – Samba's idmap_tdb Backend for Winbind</p> <h2>DESCRIPTION</h2>
<p>The idmap_tdb plugin is the default backend used by winbindd for storing SID/uid/gid mapping tables.</p>
<p>In contrast to read only backends like idmap_rid, it is an allocating backend: This means that it needs to allocate new user and group IDs in order to create new mappings.</p> <h2>IDMAP OPTIONS</h2>
<p>range = low - high</p>
<p>Defines the available matching uid and gid range for which the backend is authoritative.</p> <h2>EXAMPLES</h2>
<p>This example shows how tdb is used as the default idmap backend. This configured range is used for uid and gid allocation.</p>
 <pre>	[global]
	# &quot;backend = tdb&quot; is redundant here since it is the default
	idmap config * : backend = tdb
	idmap config * : range = 1000000-2000000</pre> <h2>AUTHOR</h2>
<p>The original Samba software and related utilities were created by Andrew Tridgell. Samba is now developed by the Samba Team as an Open Source project similar to the way the Linux kernel is developed.</p>
