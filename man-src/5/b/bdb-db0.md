---
title: "bdb.DB0(5)"
name: "bdb-db0"
section: "5"
letter: "b"
url: "/docs/linux/man/5-bdb-db0/"
description: "bdb.DB0, bdb.DBSYS1 – Contain the Backup Database and associated log"
---

<p>bdb.DB0, bdb.DBSYS1 – Contain the Backup Database and associated log</p> <h2>DESCRIPTION</h2>
<p>The <i>bdb.DB0</i> file contains the Backup Database, which records configuration information used by the AFS Backup System along with cross-indexed records of the tapes created and volumes dumped using the Backup System commands.</p>
<p>The <i>bdb.DBSYS1</i> file is a log file in which the Backup Server (<b>buserver</b> process) logs each database operation before performing it. When an operation is interrupted, the Backup Server replays the log to complete the operation.</p>
<p>Both files are in binary format and reside in the <i>/var/lib/openafs/db</i> directory on each database server machine that runs the Backup Server. When the Backup Server starts or restarts on a given machine, it establishes a connection with its peers and verifies that its copy of the <i>bdb.DB0</i> file matches the copy on the other database server machines. If not, the Backup Servers use AFS's distributed database technology, Ubik, to distribute to all of the machines the copy of the database with the highest version number.</p>
<p>Use the commands in the backup suite to administer the Backup Database. It is advisable to create a backup copy of the <i>bdb.DB0</i> file on tape on a regular basis, using the UNIX <b>tar</b> command or another local disk backup utility.</p> <h2>SEE ALSO</h2>
<p><b>backup</b>(8), <b>backup_savedb</b>(8), <b>buserver</b>(8)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
