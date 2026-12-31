---

title: "db_checkpoint(1)"
name: "db_checkpoint"
section: "1"
letter: "d"
url: "/docs/linux/man/1-db_checkpoint/"
description: "db5.3_checkpoint – Periodically checkpoint transactions"
---

<p>db5.3_checkpoint – Periodically checkpoint transactions</p> <h2>SYNOPSIS</h2>
<pre><code>db5.3_checkpoint [-1Vv] [-h home] [-k kbytes] [-L file] [-P password] [-p min]</code></pre><h2>DESCRIPTION</h2>
<p>The db5.3_checkpoint utility is a daemon process that monitors the database log, and periodically calls DB_ENV-&gt;txn_checkpoint to checkpoint it.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-1</b></dt> 
<dd>Checkpoint the log once, regardless of whether or not there has been activity since the last checkpoint and then exit.</dd> 
<dt><b>-h</b></dt> 
<dd>Specify a home directory for the database environment; by default, the current working directory is used.</dd> 
<dt><b>-k</b></dt> 
<dd>Checkpoint the database at least as often as every <b>kbytes</b> of log file are written.</dd> 
<dt><b>-L</b></dt> 
<dd>Log the execution of the db5.3_checkpoint utility to the specified file in the following format, where <i>###</i> is the process ID, and the date is the time the utility was started.  </dd>
</dl>
<dl> 
<dt>db_checkpoint: ### Wed Jun 15 01:23:45 EDT 1995</dt> 
<dd> <p>This file will be removed if the db5.3_checkpoint utility exits gracefully.</p> </dd>
</dl>
<dl> 
<dt><b>-P</b></dt> 
<dd>Specify an environment password. Although Berkeley DB utilities overwrite password strings as soon as possible, be aware there may be a window of vulnerability on systems where unprivileged users can see command-line arguments or where utilities are not able to overwrite the memory containing the command-line arguments.</dd> 
<dt><b>-p</b></dt> 
<dd>Checkpoint the database at least every <b>min</b> minutes if there has been any activity since the last checkpoint.</dd> 
<dt><b>-V</b></dt> 
<dd>Write the library version number to the standard output, and exit.</dd> 
<dt><b>-v</b></dt> 
<dd>Write the time of each checkpoint attempt to the standard output.</dd>
</dl>
<p>At least one of the <b>-1</b>, <b>-k</b>, and <b>-p</b> options must be specified.</p>
<p>The db5.3_checkpoint utility uses a Berkeley DB environment (as described for the <b>-h</b> option, the environment variable <b>DB_HOME</b>, or because the utility was run in a directory containing a Berkeley DB environment). In order to avoid environment corruption when using a Berkeley DB environment, db5.3_checkpoint should always be given the chance to detach from the environment and exit gracefully. To cause db5.3_checkpoint to release all environment resources and exit cleanly, send it an interrupt signal (SIGINT).</p>
<p>The db5.3_checkpoint utility does not attempt to create the Berkeley DB shared memory regions if they do not already exist. The application that creates the region should be started first, and once the region is created, the db5.3_checkpoint utility should be started.</p>
<p>The DB_ENV-&gt;txn_checkpoint method is the underlying method used by the db5.3_checkpoint utility. See the db_checkpoint utility source code for an example of using DB_ENV-&gt;txn_checkpoint in a IEEE/ANSI Std 1003.1 (POSIX) environment.</p>
<p>The db5.3_checkpoint utility exits 0 on success, and &gt;0 if an error occurs.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>DB_HOME</b></dt> 
<dd>If the <b>-h</b> option is not specified and the environment variable DB_HOME is set, it is used as the path of the database home, as described in DB_ENV-&gt;open.</dd>
</dl> <h2>AUTHORS</h2>
<p>Sleepycat Software, Inc. This manual page was created based on the HTML documentation for db_checkpoint from Sleepycat, by Thijs Kinkhorst &lt;thijs@kinkhorst.com&gt;, for the Debian system (but may be used by others).</p>
