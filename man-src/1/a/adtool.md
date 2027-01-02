---
title: "adtool(1)"
name: "adtool"
section: "1"
letter: "a"
url: "/docs/linux/man/1-adtool/"
description: "ADTOOL – Command-line utility for the Addresses framework"
---

<p>ADTOOL – Command-line utility for the Addresses framework</p> <h2>SYNOPSIS</h2>
<pre><code>adtool [options] command [parameters]</code></pre><h2>DESCRIPTION</h2>
<p><b>adtool</b> is a command-line utility for the Addresses framework for manipulating the address book.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-l</b></dt> 
<dd>turn on localization of property names</dd> 
<dt><b>-h</b></dt> 
<dd>turn off printing of header</dd>
</dl> <h2>PERSON MANAGEMENT COMMANDS</h2>
<dl> 
<dt><b>people</b></dt> 
<dd>Show all people (ID and name)</dd> 
<dt><b>showperson {PERSONID|me}</b></dt> 
<dd>Show a person's complete record</dd> 
<dt><b>setme PERSONID</b></dt> 
<dd>Mark the given person as the 'me' record</dd> 
<dt><b>exportimage PERSONID FILENAME</b></dt> 
<dd>Export a person's image</dd> 
<dt><b>importimage PERSONID FILENAME</b></dt> 
<dd>Export a person's image</dd>
</dl> <h2>GROUP MANAGEMENT COMMANDS</h2>
<dl> 
<dt><b>groups</b></dt> 
<dd>Show toplevel groups</dd> 
<dt><b>members GROUPID</b></dt> 
<dd>Display the members of the given group</dd> 
<dt><b>addmember GROUPID PERSONID</b></dt> 
<dd>Add a person to a group</dd> 
<dt><b>delmember GROUPID PERSONID</b></dt> 
<dd>Remove a person from a group</dd> 
<dt><b>subgroups SUPERGROUPID</b></dt> 
<dd>Show a group's subgroups</dd> 
<dt><b>addgroup [SUPERGROUPID] NAME</b></dt> 
<dd>Add a group to toplevel or the given supergroup</dd> 
<dt><b>delgroup [SUPERGROUPID] GROUPID</b></dt> 
<dd>Remove a group from toplevel or the given supergroup</dd> 
<dt><b>parentgroups {GROUPID|PERSONID}</b></dt> 
<dd>Show a record's parent group(s)</dd>
</dl> <h2>GENERAL COMMANDS</h2>
<dl> 
<dt><b>tree</b></dt> 
<dd>Show a tree view of all members and groups</dd> 
<dt><b>config</b></dt> 
<dd>Show the current address book configuration</dd> 
<dt><b>import FILE [FILE ...]</b></dt> 
<dd>Merge file(s) with the database. Supported file types: vcf, mfaddr</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>http://giesler.biz/bjoern/English/Software.html</b> <br/> <b>http://www.gnustep.org/</b></p> <h2>AUTHOR</h2>
<p>Addresses for GNUstep was written by Bjoern Giesler.</p>
<p>This manual page was written by Hubert Chan for the Debian project (but may be used by others).</p>
