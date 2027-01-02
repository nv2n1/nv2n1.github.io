---
title: "vldb_check(8)"
name: "vldb_check"
section: "8"
letter: "v"
url: "/docs/linux/man/8-vldb_check/"
description: "vldb_check – Checks the integrity of the VLDB"
---

<p>vldb_check – Checks the integrity of the VLDB</p> <h2>SYNOPSIS</h2>
<p>vldb_check -database &lt;vldb file&gt; [-uheader] [-vheader] [-servers] [-entries] [-quiet | -verbose] [-fix] [-help]</p><p>vldb_check -d &lt;vldb file&gt; [-u] [-vh] [-s] [-e] [-ve] [-f] [-h]</p><h2>DESCRIPTION</h2>
<p>The <b>vldb_check</b> command checks the integrity of the Volume Location Database (VLDB), reporting any errors or corruption it finds. If there are problems, do not issue any <b>vos</b> commands until the database is repaired.</p> <h2>CAUTIONS</h2>
<p>The results can be unpredictable if the Volume Location (VL) Server makes changes to the VLDB while this command is running. Use the <b>bos shutdown</b> command to shutdown the local <b>vlserver</b> process before running this command, or before creating a second copy of the <i>vldb.DB0</i> file (with a different name) on which to run the command.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-database</b> &lt;<i>vldb file</i>&gt;</dt> 
<dd>Names the VLDB (copy of the <i>vldb.DB0</i> file) to check. If the current working directory is not the location of the file, provide a pathname, either full or relative to the current working directory.</dd> 
<dt><b>-uheader</b></dt> 
<dd>Displays information which Ubik maintains in the database's header.</dd> 
<dt><b>-vheader</b></dt> 
<dd>Displays information which the VL Server maintains in the database's header.</dd> 
<dt><b>-servers</b> &lt;<i>authentication servers</i>&gt;+</dt> 
<dd>Outputs the server entries from the VLDB, which list the IP addresses registered for each file server machine in the cell.</dd> 
<dt><b>-entries</b></dt> 
<dd>Outputs every volume entry in the database. The information includes the volume's name and the volume ID number for each of its versions.</dd> 
<dt><b>-quiet</b></dt> 
<dd>Blocks output from going to stdout. Output to stderr is not blocked. Cannot be used with -verbose, -uheader, -servers or -entries.</dd> 
<dt><b>-verbose</b></dt> 
<dd>Reports additional information about the database, including the number of entries for each type of volume. Cannot be used with -quiet.</dd> 
<dt><b>-fix</b></dt> 
<dd>Try to fix errors in the database. If this option is given, <b>vldb_check</b> will open the given database file read-write, and will update the database file in-place. It is recommended that you backup the database file before running with this option, in case <b>vldb_check</b> removes data in order to fix the database.</dd> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>OUTPUT</h2>
<p>If there are errors in the database, the output always reports them on the standard error stream. If any options other than <b>-database</b> or <b>-help</b> are provided, the output written to the standard output stream includes additional information as described for each option in &quot;OPTIONS&quot;. The output is intended for debugging purposes and is meaningful to someone familiar with the internal structure of the VLDB.</p>
<p>The <b>-quiet</b> option can be used to suppress the standard output stream so that the command can be used more easily inside scripts.</p>
<p>The command exits with one of the following completion codes:</p>
<p>0: No errors or warnings have been encountered. 1: One or more warnings encountered. 2: One or more warnings and/or errors encountered. 4: A fatal or internal error has occurred and the program cannot proceed.</p> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must be logged in as the local superuser &quot;root&quot;.</p> <h2>SEE ALSO</h2>
<p><b>vldb.DB0</b>(5), <b>bos_shutdown</b>(8), <b>vlserver</b>(8)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
