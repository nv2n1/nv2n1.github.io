---

title: "gearadmin(1)"
name: "gearadmin"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gearadmin/"
description: "gearadmin – Gearmand Documentation, http://gearman.info/"
---

<p>gearadmin – Gearmand Documentation, http://gearman.info/</p>
<p>Run Administrative commands against a server.</p> <h2>SYNOPSIS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Provice help about the program.</dd>
</dl><dl> 
<dt><b>--create-function</b></dt> 
<dd>Create a function from the server.</dd>
</dl><dl> 
<dt><b>-h [ --host ] arg (=localhost)i</b></dt> 
<dd>Connect to the host</dd>
</dl><dl> 
<dt><b>-p [ --port ] arg (=4730)</b></dt> 
<dd>Port number or service to use for connection</dd>
</dl><dl> 
<dt><b>--drop-function</b></dt> 
<dd>Drop a function from the server.</dd>
</dl><dl> 
<dt><b>--server-version</b></dt> 
<dd>Fetch the version number for the server.</dd>
</dl><dl> 
<dt><b>--server-verbose</b></dt> 
<dd>Fetch the verbose setting for the server.</dd>
</dl><dl> 
<dt><b>--status</b></dt> 
<dd>Status for the server.</dd>
</dl><dl> 
<dt><b>--workers</b></dt> 
<dd>Workers for the server.</dd>
</dl><dl> 
<dt><b>--cancel-job</b></dt> 
<dd>Remove a given job from the server's queue.</dd>
</dl><dl> 
<dt><b>--show-unique-jobs</b></dt> 
<dd>Show unique IDs of jobs on the server.</dd>
</dl><dl> 
<dt><b>--show-jobs</b></dt> 
<dd>Show all jobs on the server.</dd>
</dl><dl> 
<dt><b>--getpid</b></dt> 
<dd>Get Process ID for the server.</dd>
</dl><dl> 
<dt><b>--priority-status</b></dt> 
<dd>Queued jobs status by priority.</dd>
</dl><dl> 
<dt><b>-S [ --ssl ]</b></dt> 
<dd>Enable SSL connections.</dd>
</dl><h2>DESCRIPTION</h2>
<p>Command line tool for manipulating gearmand servers.</p> <h2>HOME</h2>
<p>To find out more information please check: &lt;http://gearman.info/&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-gearmand/">gearmand</a>(8)</b> <b>libgearman(3)</b></p> <h2>Author</h2>
<p>Data Differential http://www.datadifferential.com/</p> <h2>Copyright</h2>
<p>2011-2014, Data Differential, http://www.datadifferential.com/</p>
