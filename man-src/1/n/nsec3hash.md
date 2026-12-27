---
title: "nsec3hash(1)"
name: "nsec3hash"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nsec3hash/"
description: "nsec3hash – generate NSEC3 hash"
---

<p>nsec3hash – generate NSEC3 hash</p> <h2>SYNOPSIS</h2>
<p>nsec3hash {salt} {algorithm} {iterations} {domain}</p><p>nsec3hash -r {algorithm} {flags} {iterations} {salt} {domain}</p><h2>DESCRIPTION</h2>
<p><b>nsec3hash</b> generates an NSEC3 hash based on a set of NSEC3 parameters. This can be used to check the validity of NSEC3 records in a signed zone.</p>
<p>If this command is invoked as <b>nsec3hash -r</b>, it takes arguments in order, matching the first four fields of an NSEC3 record followed by the domain name: <b>algorithm</b>, <b>flags</b>, <b>iterations</b>, <b>salt</b>, <b>domain</b>. This makes it convenient to copy and paste a portion of an NSEC3 or NSEC3PARAM record into a command line to confirm the correctness of an NSEC3 hash.</p> <h2>ARGUMENTS</h2> <dl> 
<dt><b>salt</b></dt> 
<dd>This is the salt provided to the hash algorithm.</dd>
</dl><dl> 
<dt><b>algorithm</b></dt> 
<dd>This is a number indicating the hash algorithm. Currently the only supported hash algorithm for NSEC3 is SHA-1, which is indicated by the number 1; consequently &quot;1&quot; is the only useful value for this argument.</dd>
</dl><dl> 
<dt><b>flags</b></dt> 
<dd>This is provided for compatibility with NSEC3 record presentation format, but is ignored since the flags do not affect the hash.</dd>
</dl><dl> 
<dt><b>iterations</b></dt> 
<dd>This is the number of additional times the hash should be performed.</dd>
</dl><dl> 
<dt><b>domain</b></dt> 
<dd>This is the domain name to be hashed.</dd>
</dl><h2>SEE ALSO</h2>
<p>BIND 9 Administrator Reference Manual, <b>RFC 5155</b> &lt;https://datatracker.ietf.org/doc/html/rfc5155.html&gt;.</p> <h2>Author</h2>
<p>Internet Systems Consortium</p> <h2>Copyright</h2>
<p>2026, Internet Systems Consortium</p>
