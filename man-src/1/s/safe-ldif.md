---
title: "safe-ldif(1)"
name: "safe-ldif"
section: "1"
letter: "s"
url: "/docs/linux/man/1-safe-ldif/"
description: "safe-ldif – verify and dump an LDIF file for backup"
---

<p>safe-ldif – verify and dump an LDIF file for backup</p> <h2>SYNOPSIS</h2>
<p>ldap-git-backup [--ldif-cmd=&lt;/path/to/ldif-dump&gt;]</p><p>ldap-git-backup --help</p><h2>DESCRIPTION</h2>
<p>Runs the command given by &quot;--ldif-cmd&quot; multiple times and returns the last output as soon as there are two consecutive invocations giving the same number of LDIF stanzas.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--ldif-cmd &lt;dump_ldif_command&gt;</b></dt> 
<dd>Specify a command to create a complete LDIF dump of the LDAP directory suitable for a backup. It should contain all entries necessary to restore the LDAP database. By default /usr/sbin/slapcat from OpenLDAP is taken.</dd> 
<dt><b>--help</b></dt> 
<dd>Prints this page.</dd>
</dl> <h2>AUTHOR</h2>
<p>Elmar S. Heeb &lt;elmar@heebs.ch&gt;</p>
