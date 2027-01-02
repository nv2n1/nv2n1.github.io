---
title: "pgagroal-admin(1)"
name: "pgagroal-admin"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pgagroal-admin/"
description: "pgagroal-admin – Administration utility for pgagroal"
---

<p>pgagroal-admin - Administration utility for pgagroal</p> <h2>SYNOPSIS</h2>
<pre><code>pgagroal-admin [ -f FILE ] [ COMMAND ]</code></pre><h2>DESCRIPTION</h2>
<p>pgagroal-admin is an administration utility for pgagroal.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-f,<b></b></b><i><b>--file</b></i><b><b> FILE</b></b></dt> 
<dd>Set the path to a user file</dd> 
<dt><b>-U<b>,</b><b></b></b><i><b>--user</b></i><b><b> USER</b></b></dt> 
<dd>Set the user name</dd> 
<dt><b>-P<b>,</b><b></b></b><i><b>--password</b></i><b><b> PASSWORD</b></b></dt> 
<dd>Set the password for the user</dd> 
<dt><b>-g<b>,</b><b> --generate</b></b></dt> 
<dd>Generate a password</dd> 
<dt><b>-l<b>,</b><b> --length</b></b></dt> 
<dd>Password length</dd> 
<dt><b>-V<b>,</b><b> --version</b></b></dt> 
<dd>Display version information</dd>
</dl><dl> 
<dt><b>-?, --help</b></dt> 
<dd>Display help</dd>
</dl><h2>COMMANDS</h2> <dl> 
<dt><b>master-key</b></dt> 
<dd>Create or update the master key. The master key will be created in the pgagroal user home directory under ~/.pgagroal</dd> 
<dt><b>user add</b></dt> 
<dd>Add a user</dd> 
<dt><b>user edit</b></dt> 
<dd>Update a user</dd> 
<dt><b>user del</b></dt> 
<dd>Delete a user</dd> 
<dt><b>user ls</b></dt> 
<dd>List all users</dd>
</dl><h2>ENVIRONMENT VARIABLES</h2> <dl> 
<dt><b>PGAGROAL_PASSWORD</b></dt> 
<dd>Provide either a key for use with the <i>master-key</i> command, or a user password for use with the <i>user add</i> or <i>user edit</i> commands. If provided, <i>pgagroal-admin</i> will not ask for the key/password interactively. Note that a password provided using the <i>--password</i> command line argument will have precedence over this variable.</dd>
</dl><h2>REPORTING BUGS</h2>
<p>pgagroal is maintained on GitHub at &lt;https://github.com/pgagroal/pgagroal&gt;</p> <h2>COPYRIGHT</h2>
<p>pgagroal is licensed under the 3-clause BSD License.</p> <h2>SEE ALSO</h2>
<p>pgagroal.conf(5), pgagroal_hba.conf(5), pgagroal_databases.conf(5), pgagroal_vault.conf(5), pgagroal(1), pgagroal-cli(1), pgagroal-vault(1)</p>
