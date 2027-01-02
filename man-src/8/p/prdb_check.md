---
title: "prdb_check(8)"
name: "prdb_check"
section: "8"
letter: "p"
url: "/docs/linux/man/8-prdb_check/"
description: "prdb_check – Checks the integrity of the Protection Database"
---

<p>prdb_check – Checks the integrity of the Protection Database</p> <h2>SYNOPSIS</h2>
<p>prdb_check -database &lt;ptdb file&gt; [-uheader] [-pheader] [-entries] [-verbose] [-help]</p><p>prdb_check -d &lt;ptdb file&gt; [-u] [-p] [-e] [-v] [-h]</p><h2>DESCRIPTION</h2>
<p>The <b>prdb_check</b> command checks the integrity of the Protection Database, reporting any errors or corruption it finds. If there are problems, do not issue any <b>pts</b> commands until the database is repaired.</p> <h2>CAUTIONS</h2>
<p>The results can be unpredictable if the Protection Server makes changes to the Protection Database while this command is running. Use the <b>bos</b> <b>shutdown</b> command to shutdown the local <b>ptserver</b> process before running this command, or before creating a second copy of the <i>prdb.DB0</i> file (with a different name) on which to run the command.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-database</b> &lt;<i>ptdb file</i>&gt;</dt> 
<dd>Names the Protection Database (copy of the <i>prdb.DB0</i> file) to check. If the current working directory is not the location of the file, provide a pathname, either full or relative to the current working directory.</dd> 
<dt><b>-uheader</b></dt> 
<dd>Displays information which Ubik maintains in the database's header.</dd> 
<dt><b>-pheader</b></dt> 
<dd>Displays information which the Protection Server maintains in the database's header.</dd> 
<dt><b>-entries</b></dt> 
<dd>Outputs every entry in the database. Some of the information is similar to that returned by the <b>pts examine</b> command.</dd> 
<dt><b>-verbose</b></dt> 
<dd>Reports additional information about the database, including the number of entries in the database and a trace of the internal database structures the command is verifying.</dd> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>OUTPUT</h2>
<p>If there are errors in the database, the output always reports them on the standard error stream. If any options other than <b>-database</b> or <b>-help</b> are provided, the output written to the standard output stream includes additional information as described for each option in &quot;OPTIONS&quot;. The output is intended for debugging purposes and is meaningful to someone familiar with the internal structure of the Protection Database.</p> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must be logged in as the local superuser &quot;root&quot;.</p> <h2>SEE ALSO</h2>
<p><b>prdb.DB0</b>(5), <b>bos_shutdown</b>(8), <b>pts_examine</b>(1), <b>ptserver</b>(8)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
