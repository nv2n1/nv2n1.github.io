---
title: "buserver(8)"
name: "buserver"
section: "8"
letter: "b"
url: "/docs/linux/man/8-buserver/"
description: "buserver – Initializes the Backup Server"
---

<p>buserver – Initializes the Backup Server</p> <h2>SYNOPSIS</h2>
<pre><code>buserver [-database &lt;database directory&gt;]
[-auditlog &lt;log path&gt;]
[-audit-interface (file | sysvmq)]
[-cellservdb &lt;cell configuration directory&gt;] [-resetdb]
[-noauth] [-smallht]
[-servers &lt;list of ubik database servers&gt;+]
[-rxbind]
[-p &lt;number of threads&gt;] [-ubikbuffers &lt;# of buffers&gt;]
[-help]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>buserver</b> command initializes the Backup Server, which runs on database server machines and maintains the Backup Database. In the conventional configuration, the binary file is located in the <i>/usr/lib/openafs</i> directory on a file server machine.</p>
<p>The <b>buserver</b> command is not normally issued at the command shell prompt, but rather placed into a database server machine's <i>/etc/openafs/BosConfig</i> file with the <b>bos create</b> command. If it is ever issued at the command shell prompt, the issuer must be logged onto a file server machine as the local superuser &quot;root&quot;.</p>
<p>As it initializes, the Backup Server process creates the two files that constitute the Backup Database, <i>bdb.DB0</i> and <i>bdb.DBSYS1</i>, in the <i>/var/lib/openafs/db</i> directory if they do not already exist. The Backup Database houses information about volume sets and entries, the dump hierarchy, Tape Coordinators, and previously performed dump sets. Use the commands in the <b>backup</b> suite to administer the database.</p>
<p>The Backup Server records a trace of its activity in the <i>/var/log/openafs/BackupLog</i> file. Use the <b>bos getlog</b> command to display the contents of the file.</p>
<p>This command does not use the syntax conventions of the AFS command suites. Provide the command name and all option names in full.</p> <h2>CAUTIONS</h2>
<p>The <b>buserver</b> process reserves port 7021 for its use. Unexpected behavior can occur if another process tries to reserve this port while the <b>buserver</b> process is running.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-database</b> &lt;<i>database directory</i>&gt;</dt> 
<dd>Specifies the pathname of an alternate directory for the Backup Database files, ending in a final slash (&quot;/&quot;). If this argument is not provided, the default is the <i>/var/lib/openafs/db</i> directory.</dd> 
<dt><b>-auditlog</b> &lt;<i>log path</i>&gt;</dt> 
<dd>Turns on audit logging, and sets the path for the audit log. The audit log records information about RPC calls, including the name of the RPC call, the host that submitted the call, the authenticated entity (user) that issued the call, the parameters for the call, and if the call succeeded or failed.</dd> 
<dt><b>-audit-interface</b> (file | sysvmq)</dt> 
<dd>Specifies what audit interface to use. Defaults to &quot;file&quot;. See <b>fileserver</b>(8) for an explanation of each interface.</dd> 
<dt><b>-cellservdb</b> &lt;<i>cell configuration directory</i>&gt;</dt> 
<dd>Specifies the pathname of the directory from which the Backup Server reads in an alternate version of the <i>CellServDB</i> file. This argument is mandatory for correct functioning when the Backup Server is running on a subset of the cell's database server machines that is not a majority of the machines listed in the standard <i>/etc/openafs/server/CellServDB</i> file (which the Backup Server consults if this argument is not provided). It is not appropriate in any other circumstances.</dd> 
<dt><b>-resetdb</b></dt> 
<dd>Removes all of the information in the Backup Database files in the <i>/var/lib/openafs/db</i> directory, leaving zero-length versions of them. The backup operator must recreate the configuration entries in the database (for volume sets, the dump hierarchy and so on) before performing backup operations.</dd> 
<dt><b>-noauth</b></dt> 
<dd>Turns off all authorization checks, and allows all connecting users to act as administrators, even unauthenticated users. The use of this option is inherently insecure, and should only be used in controlled environments for experimental or debug purposes. See <b>NoAuth</b>(5).</dd> 
<dt><b>-smallht</b></dt> 
<dd>Directs the Backup Server to use smaller internal hash tables for the Backup Database, which reduces memory requirements but can make data access take longer.</dd> 
<dt><b>-servers</b> &lt;<i>list of ubik database servers</i>&gt;+</dt> 
<dd>Specifies the database server machines on which to start the Backup Server. Use this argument if running the Backup Server on a subset of the database server machines that is not a majority of the machines listed in the <i>/etc/openafs/server/CellServDB</i> file.</dd> 
<dt><b>-rxbind</b></dt> 
<dd>Bind the Rx socket to the primary interface only. (If not specified, the Rx socket will listen on all interfaces.)</dd> 
<dt><b>-p</b> &lt;<i>number of threads</i>&gt;</dt> 
<dd>Sets the number of server lightweight processes (LWPs or pthreads) to run. Provide a positive integer from the range 3 to 16. The default value is 3.</dd> 
<dt><b>-ubikbuffers</b> &lt;<i># of buffers</i>&gt;</dt> 
<dd>Sets the number of internal buffers used for maintaining the ubik database. The default is 400. If the buserver runs out of free buffers, errors can occur while trying to modify ubik data. It is not recommended to change this setting.</dd> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The following example <b>bos create</b> command creates a &quot;buserver&quot; process on the file server machine &quot;fs3.example.com&quot;. It appears here on two lines only for legibility.</p>

<pre>   % bos create -server fs3.example.com -instance buserver \
                -type simple -cmd /usr/lib/openafs/buserver
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must be logged in as the superuser &quot;root&quot; on a file server machine to issue the command at a command shell prompt. It is conventional instead to create and start the process by issuing the <b>bos create</b> command.</p> <h2>SEE ALSO</h2>
<p><b>BackupLog</b>(5), <b>BosConfig</b>(5), <b>CellServDB</b>(5), <b>bdb.DB0</b>(5), <b>backup</b>(8), <b>bos_create</b>(8), <b>bos_getlog</b>(8)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
