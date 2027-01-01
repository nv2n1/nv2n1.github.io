---
title: "slapd-collations.conf(5)"
name: "slapd-collations-conf"
section: "5"
letter: "s"
url: "/docs/linux/man/5-slapd-collations-conf/"
description: "/etc/dirsrv/config/slapd-collations.conf – Contains the language tags and OID's used in 389 Directory Server."
---

<p>/etc/dirsrv/config/slapd-collations.conf – Contains the language tags and OID's used in 389 Directory Server.</p>
 <h2>SYNOPSIS</h2>
<pre><code>/etc/dirsrv/config/slapd-collations.conf</code></pre><h2>DESCRIPTION</h2>
<p>slapd-collations.conf</p>
<p>This file contains all the collation rules (tags and OID's) that are used by the Directory Server.</p>
 <h2>SYNTAX</h2>
<dl> 
<dt>collation</dt> 
<dd>This parameter is laid out as following: language, country, variant, strength, decomposition, oid, oid ...  </dd>
</dl> <h2>EXAMPLE</h2>
<p>collation &quot;&quot; &quot;&quot; &quot;&quot; 1 3 2.16.840.1.113730.3.3.2.0.1 default <br/> collation ar &quot;&quot; &quot;&quot; 1 3 2.16.840.1.113730.3.3.2.1.1 ar <br/> collation be &quot;&quot; &quot;&quot; 1 3 2.16.840.1.113730.3.3.2.2.1 be be-BY <br/> ... <br/> ...</p>
 <h2>AUTHOR</h2>
<p>slapd-collations.conf was written by the 389 Project.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to https://github.com/389ds/389-ds-base/issues/new</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2018 Red Hat, Inc.</p>
