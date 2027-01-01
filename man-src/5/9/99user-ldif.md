---
title: "99user.ldif(5)"
name: "99user-ldif"
section: "5"
letter: "9"
url: "/docs/linux/man/5-99user-ldif/"
description: "/etc/dirsrv/schema/99user.ldif – LDIF file containing custom LDAP Schema for 389 Directory Server."
---

<p>/etc/dirsrv/schema/99user.ldif – LDIF file containing custom LDAP Schema for 389 Directory Server.</p>
 <h2>SYNOPSIS</h2>
<pre><code>/etc/dirsrv/schema/99user.ldif</code></pre><h2>DESCRIPTION</h2>
<p>99user.ldif</p>
<p>This file contains user defined, or custom, LDAP schema definitions (attributes and objectclasses) used by the Directory Server.</p>
 <h2>SYNTAX</h2>
<p>attributeTypes: VALUE <br/> objectClasses: VALUE</p>
 <h2>EXAMPLE</h2>
<p>dn: cn=schema <br/> attributeTypes: ( 1.1.1.1.1.1.1 NAME 'myNewAttribute' DESC 'Custom defined attribute type' SYNTAX 1.3.6.1.4.1.1466.115.121.1.15 SINGLE-VALUE X-ORIGIN <br/> objectClasses: ( 1.1.1.1.1.1.1.2 NAME 'myNewObjectcass' DESC 'Custom defined objectclass' SUP top MUST ( myNewAttribute ) MAY ( uid $ cn ) X-ORIGIN 'user-defined' )</p>
 <h2>AUTHOR</h2>
<p>99user.ldif was written by the 389 Project.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to https://github.com/389ds/389-ds-base/issues/new</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2018 Red Hat, Inc.</p>
