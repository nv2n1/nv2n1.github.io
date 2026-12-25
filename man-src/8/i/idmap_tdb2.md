---
title: "idmap_tdb2(8)"
name: "idmap_tdb2"
section: "8"
letter: "i"
url: "/docs/linux/man/8-idmap_tdb2/"
description: "idmap_tdb2 – Samba's idmap_tdb2 Backend for Winbind"
---

<p>idmap_tdb2 – Samba's idmap_tdb2 Backend for Winbind</p> <h2>DESCRIPTION</h2>
<p>The idmap_tdb2 plugin is a substitute for the default idmap_tdb backend used by winbindd for storing SID/uid/gid mapping tables in clustered environments with Samba and CTDB.</p>
<p>In contrast to read only backends like idmap_rid, it is an allocating backend: This means that it needs to allocate new user and group IDs in order to create new mappings.</p> <h2>IDMAP OPTIONS</h2>
<p>range = low - high</p>
<p>Defines the available matching uid and gid range for which the backend is authoritative.</p>
<p>script</p>
<p>This option can be used to configure an external program for performing id mappings instead of using the tdb counter. The mappings are then stored int tdb2 idmap database. For details see the section on IDMAP SCRIPT below.</p> <h2>IDMAP SCRIPT</h2>
<p>The tdb2 idmap backend supports an external program for performing id mappings through the smb.conf option <i>idmap config * : script</i> or its deprecated legacy form <i>idmap : script</i>.</p>
<p>The mappings obtained by the script are then stored in the idmap tdb2 database instead of mappings created by the incrementing id counters. It is therefore important that the script covers the complete range of SIDs that can be passed in for SID to Unix ID mapping, since otherwise SIDs unmapped by the script might get mapped to IDs that had previously been mapped by the script.</p>
<p>The script should accept the following command line options.</p>
 <pre>	SIDTOID S-1-xxxx
	IDTOSID UID xxxx
	IDTOSID GID xxxx</pre> <p>And it should return one of the following responses as a single line of text.</p>
 <pre>	UID:yyyy
	GID:yyyy
	SID:yyyy
	ERR:yyyy</pre> <h2>EXAMPLES</h2>
<p>This example shows how tdb2 is used as the default idmap backend.</p>
 <pre>	[global]
	idmap config * : backend = tdb2
	idmap config * : range = 1000000-2000000</pre> <p>This example shows how tdb2 is used as the default idmap backend using an external program via the script parameter:</p>
 <pre>	[global]
	idmap config * : backend = tdb2
	idmap config * : range = 1000000-2000000
	idmap config * : script = /usr/local/samba/bin/idmap_script.sh</pre> <h2>AUTHOR</h2>
<p>The original Samba software and related utilities were created by Andrew Tridgell. Samba is now developed by the Samba Team as an Open Source project similar to the way the Linux kernel is developed.</p>
