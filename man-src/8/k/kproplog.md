---
title: "kproplog(8)"
name: "kproplog"
section: "8"
letter: "k"
url: "/docs/linux/man/8-kproplog/"
description: "kproplog – display the contents of the Kerberos principal update log"
---

<p>kproplog – display the contents of the Kerberos principal update log</p> <h2>SYNOPSIS</h2>
<pre><code>kproplog [-h] [-e num] [-v] kproplog [-R]</code></pre><h2>DESCRIPTION</h2>
<p>The kproplog command displays the contents of the KDC database update log to standard output. It can be used to keep track of incremental updates to the principal database. The update log file contains the update log maintained by the <i>kadmind</i> process on the primary KDC server and the <i>kpropd</i> process on the replica KDC servers. When updates occur, they are logged to this file. Subsequently any KDC replica configured for incremental updates will request the current data from the primary KDC and update their log file with any updates returned.</p>
<p>The kproplog command requires read access to the update log file. It will display update entries only for the KDC it runs on.</p>
<p>If no options are specified, kproplog displays a summary of the update log. If invoked on the primary, kproplog also displays all of the update entries. If invoked on a replica KDC server, kproplog displays only a summary of the updates, which includes the serial number of the last update received and the associated time stamp of the last update.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-R</b></dt> 
<dd>Reset the update log. This forces full resynchronization. If used on a replica then that replica will request a full resync. If used on the primary then all replicas will request full resyncs.</dd> 
<dt><b>-h</b></dt> 
<dd>Display a summary of the update log. This information includes the database version number, state of the database, the number of updates in the log, the time stamp of the first and last update, and the version number of the first and last update entry.</dd> 
<dt><b>-e</b> <i>num</i></dt> 
<dd>Display the last <i>num</i> update entries in the log. This is useful when debugging synchronization between KDC servers.</dd> 
<dt><b>-v</b></dt> 
<dd>Display individual attributes per update. An example of the output generated for one entry:</dd>
</dl> 
<pre>Update Entry
   Update serial # : 4
   Update operation : Add
   Update principal : test@EXAMPLE.COM
   Update size : 424
   Update committed : True
   Update time stamp : Fri Feb 20 23:37:42 2004
   Attributes changed : 6
         Principal
         Key data
         Password last changed
         Modifying principal
         Modification time
         TL data
</pre>
<h2>ENVIRONMENT</h2>
<p>See <i>kerberos</i> for a description of Kerberos environment variables.</p> <h2>SEE ALSO</h2>
<p><i>kpropd</i>, <i>kerberos</i></p> <h2>AUTHOR</h2>
<p>MIT</p> <h2>COPYRIGHT</h2>
<p>1985-2025, MIT</p>
