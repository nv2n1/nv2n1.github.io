---
title: "pt_util(8)"
name: "pt_util"
section: "8"
letter: "p"
url: "/docs/linux/man/8-pt_util/"
description: "pt_util – Load or dump a Protection Server database"
---

<p>pt_util – Load or dump a Protection Server database</p> <h2>SYNOPSIS</h2>
<pre><code>pt_util
[-w] [-user] [-group]
[-members] [-name] [-system]
[-xtra] [-prdb &lt;prdb file&gt;]
[-datafile &lt;data file&gt;] [-help]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>pt_util</b> command can be used to load or dump the protection database. It should only be used when <b>ptserver</b> is not running.</p>
<p>The most likely reason to use it is to initialize the protection database when bringing up a new cell. The current syntax for this, presented below, needs improvement. <b>pt_util</b> can also be used when problems are suspected with the database. It can be used to dump the database or portions thereof, in several different ways, and to reload it.</p>
<p>The textual representation of the database has the following form: For users,</p>

<pre>    name flags/quota viceid ownerid creatorid
</pre>
<p>For groups,</p>

<pre>    name flags/quota viceid ownerid creatorid
     a-username a-user-viceid
</pre>
<p>The second line is repeated for each member of the group. When reading the database, membership is not reported unless <b>-members</b> is also included.</p> <h2>OPTIONS</h2>
<p>If you don't specify any options, the only thing you'll learn is the ubik database epoch and version.</p>
<dl> 
<dt><b>-w</b></dt> 
<dd>Write to the protection database instead of reading. Only the file arguments make sense in combination with this argument.</dd> 
<dt><b>-user</b></dt> 
<dd>When reading, display users.</dd> 
<dt><b>-group</b></dt> 
<dd>When reading, display groups (but not necessarily members).</dd> 
<dt><b>-members</b></dt> 
<dd>When reading, display groups and also group members.</dd> 
<dt><b>-name</b></dt> 
<dd>When reading, follow name hashes, instead of id hashes. This may print different information if the database was corrupted. Otherwise, it should print exactly the same information, except in a different order.</dd> 
<dt><b>-system</b></dt> 
<dd>When reading, display system data, or more precisely, do not display entries with a viced &lt;= -32768 or &gt;= +97537.</dd> 
<dt><b>-xtra</b></dt> 
<dd>When reading, display extra users and groups, or more precisely, do not display entries that are in the range -32767...+97536 inclusive.</dd> 
<dt><b>-prdb</b> &lt;<i>prdb file</i>&gt;</dt> 
<dd>Specifies the complete pathname of the file in which the Protection Database resides. Provide the complete name, including the ending <i>.DB0</i>.</dd> 
<dt><b>-datafile</b> &lt;<i>data file</i>&gt;</dt> 
<dd>Specify the file to which to dump (or <b>-w</b> from which to read) textual database records.</dd> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>CAUTIONS</h2>
<p>Entry timestamps and other information is not preserved when dumping the protection database.</p> <h2>EXAMPLES</h2>
<p>The following example shows how to initialize the database from scratch.</p>
<p>Before you do this, make sure <b>ptserver</b> is not running. If you have multiple database servers, make sure <i>prdb.*</i> does not exist on any server machine.</p>
<p>Now, type this in EXACTLY, including the leading space on the line indicated. But do use Control-D at the end, not up-arrow D.</p>

<pre>    pt_util -w
    admin 128/20 1 -204 -204
    system:administrators 130/20 -204 -204 -204
     admin 1
    ^D
</pre>
<p>You will see this:</p>

<pre>    # pt_util -w
    pt_util: /var/lib/openafs/db/prdb.DB0: Bad UBIK_MAGIC. Is 0 should be 354545
    Ubik Version is: 2.0
    admin 128/20 1 -204 -204
    system:administrators 130/20 -204 -204 -204
    Error while creating system:administrators: Entry for id already exists
     admin 1
    pt_util: Ubik Version number changed during execution.
    Old Version = 2.0, new version = 33554432.0
    #
</pre>
<p>To make a complete copy of the database,</p>

<pre>    # pt_util -user -members -datafile /tmp/out
</pre>
<p>To load from the complete copy,</p>

<pre>    # pt_util -w -datafile /tmp/out
</pre>
<p>Don't do this until you read cautions, above.</p> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must be logged in as the superuser &quot;root&quot; on a database server machine to use <b>pt_util</b>.</p> <h2>SEE ALSO</h2>
<p><b>prdb.DB0</b>(5), <b>ptserver</b>(8)</p> <h2>COPYRIGHT</h2>
<p>The following copyright covers this documentation:</p>
<p>Copyright (c) 2005 The Regents of the University of Michigan. ALL RIGHTS RESERVED.</p>
<p>Permission is granted to use, copy, create derivative works and redistribute this software and such derivative works for any purpose, so long as the name of the University of Michigan is not used in any advertising or publicity pertaining to the use or distribution of this software without specific, written prior authorization. If the above copyright notice or any other identification of the University of Michigan is included in any copy of any portion of this software, then the disclaimer below must also be included.</p>
<p>This software is provided as is, without representation from the University of Michigan as to its fitness for any purpose, and without warranty by the University of Michigan of any kind, either express or implied, including without limitation the implied warranties of merchantability and fitness for a particular purpose. The regents of the University of Michigan shall not be liable for any damages, including special, indirect, incidental, or consequential damages, with respect to any claim arising out of or in connection with the use of the software, even if it has been or is hereafter advised of the possibility of such damages.</p>
