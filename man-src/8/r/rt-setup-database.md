---
title: "rt-setup-database(8)"
name: "rt-setup-database"
section: "8"
letter: "r"
url: "/docs/linux/man/8-rt-setup-database/"
description: "rt-setup-database – Set-up the database for Request Tracker"
---

<p>rt-setup-database – Set-up the database for Request Tracker</p> <h2>SYNOPSIS</h2>
<pre><code>    rt-setup-database --action ...</code></pre><h2>OPTIONS</h2>
<dl> 
<dt>action</dt> 
<dd>Several actions can be combined using comma separated list.</dd>
</dl> <dl> 
<dt>init</dt> 
<dd>Initialize the database. This is combination of multiple actions listed below. Create DB, schema, setup ACL, insert core data and initial data.</dd> 
<dt>upgrade</dt> 
<dd>Apply all needed schema/ACL/content updates (will ask for version to upgrade from)</dd> 
<dt>create</dt> 
<dd>Create the database.</dd> 
<dt>drop</dt> 
<dd>Drop the database. This will <b>ERASE ALL YOUR DATA</b>.</dd> 
<dt>schema</dt> 
<dd>Initialize only the database schema <p>To use a local or supplementary datafile, specify it using the '--datadir' option below.</p> </dd> 
<dt>acl</dt> 
<dd>Initialize only the database ACLs <p>To use a local or supplementary datafile, specify it using the '--datadir' option below.</p> </dd> 
<dt>coredata</dt> 
<dd>Insert data into RT's database. This data is required for normal functioning of any RT instance.</dd> 
<dt>insert</dt> 
<dd>Insert data into RT's database. By default, will use RT's installation data. To use a local or supplementary datafile, specify it using the '--datafile' option below.</dd>
</dl> 
<dl> 
<dt>datafile</dt> 
<dd>file path of the data you want to action on <p>e.g. &quot;--datafile /path/to/datafile&quot;</p> </dd> 
<dt>datadir</dt> 
<dd>Used to specify a path to find the local database schema and ACLs to be installed. <p>e.g. &quot;--datadir /path/to/&quot;</p> </dd> 
<dt>dba</dt> 
<dd>DBA's username</dd> 
<dt>dba-password</dt> 
<dd>DBA's password</dd> 
<dt>prompt-for-dba-password</dt> 
<dd>Ask for the database administrator's (DBA) password interactively</dd> 
<dt>skip-create</dt> 
<dd>for 'init': skip creating the database and the user account, so we don't need administrator privileges</dd> 
<dt>root-password-file</dt> 
<dd>for 'init' and 'insert': rather than using the default administrative password for RT's &quot;root&quot; user, use the password in this file.</dd> 
<dt>package</dt> 
<dd>the name of the entity performing a create or upgrade. Used for logging changes in the DB. Defaults to RT, otherwise it should be the fully qualified package name of the extension or plugin making changes to the DB.</dd> 
<dt>ext-version</dt> 
<dd>current version of extension making a change. Not needed for RT since RT has a more elaborate system to track upgrades across multiple versions.</dd> 
<dt>upgrade-from</dt> 
<dd>for 'upgrade': specifies the version to upgrade from, and do not prompt for it if it appears to be a valid version.</dd> 
<dt>upgrade-to</dt> 
<dd>for 'upgrade': specifies the version to upgrade to, and do not prompt for it if it appears to be a valid version.</dd>
</dl>
