---

title: "dbwrap_tool(1)"
name: "dbwrap_tool"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dbwrap_tool/"
description: "dbwrap_tool – low level TDB/CTDB manipulation tool using the dbwrap interface"
---

<p>dbwrap_tool – low level TDB/CTDB manipulation tool using the dbwrap interface</p> <h2>SYNOPSIS</h2>
<pre><code>dbwrap_tool [-?|--help] [--usage] [--persistent]
    [--non-persistent] [-d|--debuglevel=DEBUGLEVEL] [--debug-stdout]
    [--configfile=CONFIGFILE] [--option=name=value]
    [-l|--log-basename=LOGFILEBASE] [--leak-report] [--leak-report-full]
    {&lt;database&gt;} {&lt;operation&gt;}
    [&lt;key&gt; [&lt;type&gt; [&lt;value&gt;]]]</code></pre><h2>DESCRIPTION</h2>
<p>This tool is part of the <b><a href="/docs/linux/man/7-samba/">samba</a></b>(7) suite.</p>
<p>The dbwrap_tool program is used to read and manipulate TDB/CTDB databases using the dbwrap interface.</p>
<p>The following database operations are available:</p> 
<p>•fetch: fetch a record</p>

<p>•store: create or modify a record</p>

<p>•delete: remove a record</p>

<p>•exists: test for existence of a record</p>

<p>•erase: remove all records</p>

<p>•listkeys: list all available records</p>

<p>•listwatchers: list processes, which are waiting for changes in a record</p>
 <p>The following types are available:</p> 
<p>•int32: signed 32bit integer</p>

<p>•uint32: unsigned 32bit integer</p>

<p>•string: &quot;hello world&quot;</p>

<p>•hex: hex strings like &quot;68656C6C6F20776F726C6400&quot; (&quot;hello world&quot;)</p>
 <h2>OPTIONS</h2>
<p>--persistent</p>
<p>Open the database as a persistent database.</p><p>Exactly one of --persistent and --non-persistent must be specified.</p> <p>--non-persistent</p>
<p>Open the database as a non-persistent database.</p><p>Caveat: opening a database as non-persistent when there is currently no other opener will wipe the database.</p>
<p>Exactly one of --persistent and --non-persistent must be specified.</p> <p>-?|--help</p>
<p>Print a summary of command line options.</p>
<p>--usage</p>
<p>Display brief usage message.</p>
<p>-d|--debuglevel=level</p>
<p><i>level</i> is an integer from 0 to 10. The default value if this parameter is not specified is 1 for client applications.</p><p>The higher this value, the more detail will be logged to the log files about the activities of the server. At level 0, only critical errors and serious warnings will be logged. Level 1 is a reasonable level for day-to-day running - it generates a small amount of information about operations carried out.</p>
<p>Levels above 1 will generate considerable amounts of log data, and should only be used when investigating a problem. Levels above 3 are designed for use only by developers and generate HUGE amounts of log data, most of which is extremely cryptic.</p>
<p>Note that specifying this parameter here will override the <b>log level</b> parameter in the /etc/samba/smb.conf file.</p> <p>--debug-stdout</p>
<p>This will redirect debug output to STDOUT. By default all clients are logging to STDERR.</p>
<p>--configfile=&lt;configuration file&gt;</p>
<p>The file specified contains the configuration details required by the client. The information in this file can be general for client and server or only provide client specific like options such as <b>client smb encrypt</b>. See /etc/samba/smb.conf for more information. The default configuration file name is determined at compile time.</p>
<p>--option=&lt;name&gt;=&lt;value&gt;</p>
<p>Set the <b>smb.conf</b>(5) option &quot;&lt;name&gt;&quot; to value &quot;&lt;value&gt;&quot; from the command line. This overrides compiled-in defaults and options read from the configuration file. If a name or a value includes a space, wrap whole --option=name=value into quotes.</p>
<p>-l|--log-basename=logdirectory</p>
<p>Base directory name for log/debug files. The extension <b>&quot;.progname&quot;</b> will be appended (e.g. log.smbclient, log.smbd, etc...). The log file is never removed by the client.</p>
<p>--leak-report</p>
<p>Enable talloc leak reporting on exit.</p>
<p>--leak-report-full</p>
<p>Enable full talloc leak reporting on exit.</p>
<p>-V|--version</p>
<p>Prints the program version number.</p> <h2>COMMANDS</h2> <h3>fetch</h3>
<p>dbwrap_tool &lt;database&gt; fetch &lt;key&gt; &lt;type&gt; </p> <h3>store</h3>
<p>dbwrap_tool &lt;database&gt; store &lt;key&gt; &lt;type&gt; &lt;value&gt; 		</p> <h3>delete</h3>
<p>dbwrap_tool &lt;database&gt; delete &lt;key&gt; 		</p> <h3>exists</h3>
<p>dbwrap_tool &lt;database&gt; exists &lt;key&gt; 		</p> <h3>erase</h3>
<p>dbwrap_tool &lt;database&gt; erase</p> <h3>listkeys</h3>
<p>dbwrap_tool &lt;database&gt; listkeys 		</p> <h3>listwatchers</h3>
<p>dbwrap_tool &lt;database&gt; listwatchers 		</p> <h2>EXAMPLES</h2>
<p>List all keys from winbindd_idmap.tdb</p>
<p>dbwrap_tool --persistent winbindd_idmap.tdb listkeys</p>
<p>Fetch record with key &quot;USER HWM&quot; as uint32</p>
<p>dbwrap_tool --persistent winbindd_idmap.tdb fetch &quot;USER HWM&quot; uint32</p>
<p>Remove record with key &quot;USER HWM&quot;</p>
<p>dbwrap_tool --persistent winbindd_idmap.tdb remove &quot;USER HWM&quot;</p>
<p>Store and overwrite record &quot;USER HWM&quot; with value 214</p>
<p>uint32: dbwrap_tool --persistent winbindd_idmap.tdb store &quot;USER HWM&quot; uint32 214 hex: dbwrap_tool --persistent winbindd_idmap.tdb store &quot;USER HWM&quot; hex D6000000</p> <h2>NOTES</h2>
<p>Use with caution!</p> <h2>VERSION</h2>
<p>This man page is part of version 4.24.7-Ubuntu-4.24.7+dfsg-1ubuntu1 of the Samba suite.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-smbd/">smbd</a></b>(8), <b><a href="/docs/linux/man/7-samba/">samba</a></b>(7)</p> <h2>AUTHOR</h2>
<p>The original Samba software and related utilities were created by Andrew Tridgell. Samba is now developed by the Samba Team as an Open Source project similar to the way the Linux kernel is developed.</p>
<p>The dbwrap_tool manpage was written by Bjoern Baumbach.</p>
