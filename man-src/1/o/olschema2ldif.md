---
title: "olschema2ldif(1)"
name: "olschema2ldif"
section: "1"
letter: "o"
url: "/docs/linux/man/1-olschema2ldif/"
description: "olschema2ldif – Converts LDAP schema's to LDB-compatible LDIF"
---

<p>oLschema2ldif – Converts LDAP schema's to LDB-compatible LDIF</p> <h2>SYNOPSIS</h2>
<pre><code>oLschema2ldif [-I INPUT-FILE]
    [-O OUTPUT-FILE]</code></pre><h2>DESCRIPTION</h2>
<p>oLschema2ldif is a simple tool that converts standard OpenLDAP schema files to a LDIF format that is understood by LDB.</p> <h2>OPTIONS</h2>
<p>-I input-file</p>
<p>OpenLDAP schema to read. If none are specified, the schema file will be read from standard input.</p>
<p>-O output-file</p>
<p>File to write ldif version of schema to.</p> <h2>VERSION</h2>
<p>This man page is correct for version 4.0 of the Samba suite.</p> <h2>SEE ALSO</h2>
<p>ldb(7), ldbmodify, ldbdel, <a href="/docs/linux/man/5-ldif/">ldif</a>(5)</p> <h2>AUTHOR</h2>
<p>ldb was written by <b>Andrew Tridgell</b>[1]. oLschema2ldif was written by <b>Simo Sorce</b>[2].</p>
<p>If you wish to report a problem or make a suggestion then please see the <b>http://ldb.samba.org/</b> web site for current contact and maintainer information.</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>Andrew Tridgell</dd>
</dl>
<p>https://www.samba.org/~tridge/</p>
<dl> 
<dt> 2.</dt> 
<dd>Simo Sorce</dd>
</dl>
<p>mailto:idra@samba.org</p>
