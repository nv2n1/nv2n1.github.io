---
title: "ldap-git-backup(1)"
name: "ldap-git-backup"
section: "1"
letter: "l"
url: "/docs/linux/man/1-ldap-git-backup/"
description: "ldap-git-backup – check in LDIF from an LDAP server into a GIT repository"
---

<p>ldap-git-backup – check in LDIF from an LDAP server into a GIT repository</p> <h2>SYNOPSIS</h2>
<p>ldap-git-backup [options]</p><p>ldap-git-backup --help</p><h2>DESCRIPTION</h2>
<p>ldap-git-backup takes an LDIF dump of an LDAP server and updates a GIT repository that serves as a versioned backup.</p>
<p>ldap-git-backup splits the LDIF data into separate entries. It constructs unique but stable file names using a combination of the creation time stamp for ordering and the DN as the unique key for an entry.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--ldif-cmd &lt;dump_ldif_command&gt;</b></dt> 
<dd>Specify a command to create a complete LDIF dump of the LDAP directory suitable for a backup. It should contain all entries necessary to restore the LDAP database. By default &quot;/usr/sbin/safe-ldif&quot; is taken which calls &quot;/usr/sbin/slapcat&quot; from OpenLDAP. <p>If you have access to an LDAP server over the network you can use ldapsearch as your &quot;--ldif-cmd&quot;. Example:</p> </dd>
</dl> 
<pre>  --ldif-cmd 'ldapsearch -u -x -o ldif-wrap=no \
  -H ldaps://ldap.example.org -b dc=example,dc=org'
</pre> <p>If you need to log in to a certain server first you would use something along the lines of</p>

<pre>  --ldif-cmd 'ssh host.example.org ldapsearch -u -x -o ldif-wrap=no \
  -H ldaps://ldap.example.org -b dc=example,dc=org'
</pre> <p>You can make this as complicated as you like as long as it fits into a one line command. If you need more you may want to create a script for the purpose.</p> <dl> 
<dt><b>--backup-dir &lt;backup_directory&gt;</b></dt> 
<dd>Specify the directory where the GIT repository for the versioned backup is held. Default: <i>/var/backups/ldap</i></dd> 
<dt><b>--commit-msg &lt;commit_string&gt;</b></dt> 
<dd>Specify a custom commit message. Default: ldap-git-backup <p>Example:</p> </dd>
</dl> 
<pre>  --commit-msg &quot;Import $(date --rfc-3339=seconds)&quot;
</pre> 
<dl> 
<dt><b>--commit-date &lt;date_string&gt;</b></dt> 
 
<dt><b>--commit-date &lt;file&gt;</b></dt> 
<dd>Specify a custom commit date. If a file is given its modification time is used.</dd> 
<dt><b>--no-gc</b></dt> 
<dd>Do not perform a garbage collection (git gc) after checking in the new backup. By default gc is done so as to keep the size of the backup down. You may want to skip gc for the occasional backup run but leave it on for the scheduled backups.</dd> 
<dt><b>--help</b></dt> 
<dd>Prints this page.</dd>
</dl> <h2>AUTHOR</h2>
<p>Elmar S. Heeb &lt;elmar@heebs.ch&gt;</p>
