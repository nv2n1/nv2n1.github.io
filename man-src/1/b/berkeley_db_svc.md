---

title: "berkeley_db_svc(1)"
name: "berkeley_db_svc"
section: "1"
letter: "b"
url: "/docs/linux/man/1-berkeley_db_svc/"
description: "berkeley_db5.3_svc – Berkeley DB RPC server"
---

<p>berkeley_db5.3_svc – Berkeley DB RPC server</p> <h2>SYNOPSIS</h2>
<pre><code>berkeley_db5.3_svc [-Vv] [-h home] [-I seconds] [-L file] [-t seconds] [-T seconds]</code></pre><h2>DESCRIPTION</h2>
<p>The berkeley_db5.3_svc utility is the Berkeley DB RPC server.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Add the specified home directory to the list of allowed home directories that can be specified by the client. The home directory should be an absolute pathname. The last component of each home directory specified must be unique because that is how clients specify which database environment they want to join. <p>Recovery will be run on each specified environment before the server begins accepting requests from clients. For this reason, only one copy of the server program should ever be run at any time because recovery must always be single-threaded.</p> </dd> 
<dt><b>-I</b></dt> 
<dd>Set the default idle timeout for client environments to the specified number of seconds. The default timeout is 24 hours.</dd> 
<dt><b>-L</b></dt> 
<dd>Log the execution of the berkeley_db5.3_svc utility to the specified file in the following format, where <i>###</i> is the process ID, and the date is the time the utility was started. <p>berkeley_db5.3_svc: ### Wed Jun 15 01:23:45 EDT 1995</p> <p>This file will be removed if the berkeley_db5.3_svc utility exits gracefully.</p> </dd> 
<dt><b>-t</b></dt> 
<dd>Set the default timeout for client resources (idle transactions and cursors) to the specified number of seconds. When the timeout expires, if the resource is a transaction, it is aborted; if the resource is a cursor, it is closed. The default timeout is 5 minutes.</dd> 
<dt><b>-T</b></dt> 
<dd>Set the maximum timeout allowed for client resources. The default timeout is 20 minutes. If a client application requests a server timeout greater than the maximum timeout set for this server, the client's timeout will be capped at the maximum timeout value.</dd> 
<dt><b>-V</b></dt> 
<dd>Write the library version number to the standard output, and exit.</dd> 
<dt><b>-v</b></dt> 
<dd>Run in verbose mode.</dd>
</dl>
<p>The berkeley_db5.3_svc utility exits 0 on success, and &gt;0 if an error occurs.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>DB_HOME</b></dt> 
<dd>If the <b>-h</b> option is not specified and the environment variable DB_HOME is set, it is used as the path of the database home, as described in DB_ENV-&gt;open.</dd>
</dl> <h2>AUTHORS</h2>
<p>Sleepycat Software, Inc. This manual page was created based on the HTML documentation for berkeley_db_svc from Sleepycat, by Thijs Kinkhorst &lt;thijs@kinkhorst.com&gt;, for the Debian system (but may be used by others).</p>
