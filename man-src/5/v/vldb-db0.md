---
title: "vldb.DB0(5)"
name: "vldb-db0"
section: "5"
letter: "v"
url: "/docs/linux/man/5-vldb-db0/"
description: "vldb.DB0, vldb.DBSYS1 – Contain the Volume Location Database and associated log"
---

<p>vldb.DB0, vldb.DBSYS1 – Contain the Volume Location Database and associated log</p> <h2>DESCRIPTION</h2>
<p>The file <i>vldb.DB0</i> contains the Volume Location Database (VLDB), which tracks the location of all AFS volumes stored on file server machines in the cell. The Volume Location (VL) Server (<b>vlserver</b> process) provides information from the database to Cache Managers when they need to access AFS data.</p>
<p>The file <i>vldb.DBSYS1</i> is a log file in which the VL Server logs each database operation before performing it. When an operation is interrupted, the VL Server replays the log to complete the operation.</p>
<p>Both files are in binary format and reside in the <i>/var/lib/openafs/db</i> directory on each of the cell's database server machines. When the VL Server starts or restarts on a given machine, it establishes a connection with its peers and verifies that its copy of the database matches the copy on the other database server machines. If not, the VL Servers call on AFS's distributed database technology, Ubik, to distribute to all of the machines the copy of the database with the highest version number.</p>
<p>Always use the commands in the <b>vos</b> suite to administer the VLDB. It is advisable to create an archive copy of the database on a regular basis, using a tool such as the UNIX <b>tar</b> command.</p> <h2>SEE ALSO</h2>
<p><b>vldb_check</b>(8), <b>vlserver</b>(8), <b>vos</b>(1)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
