---
title: "prdb.DB0(5)"
name: "prdb-db0"
section: "5"
letter: "p"
url: "/docs/linux/man/5-prdb-db0/"
description: "prdb.DB0, prdb.DBSYS1 – Contain the Protection Database and associated log"
---

<p>prdb.DB0, prdb.DBSYS1 – Contain the Protection Database and associated log</p> <h2>DESCRIPTION</h2>
<p>The <i>prdb.DB0</i> file contains the Protection Database, which maps AFS user, machine, and group names to their respective IDs (AFS UIDs and GIDs) and tracks group memberships. The Protection Server (<b>ptserver</b> process) uses the information in the database to help the File Server grant data access to authorized users.</p>
<p>The <i>prdb.DBSYS1</i> file is a log file in which the Protection Server logs each database operation before performing it. When an operation is interrupted, the Protection Server replays the log to complete the operation.</p>
<p>Both files are in binary format and reside in the <i>/var/lib/openafs/db</i> directory on each of the cell's database server machines. When the Protection Server starts or restarts on a given machine, it establishes a connection with its peers and verifies that its copy of the database matches the copy on the other database server machines. If not, the Protection Servers call on AFS's distributed database technology, Ubik, to distribute to all of the machines the copy of the database with the highest version number.</p>
<p>Always use the commands in the <b>pts</b> suite to administer the Protection Database. It is advisable to create an archive copy of the database on a regular basis, using a tool such as the UNIX <b>tar</b> command.</p> <h2>SEE ALSO</h2>
<p><b>prdb_check</b>(8), <b>pts</b>(1), <b>ptserver</b>(8)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
