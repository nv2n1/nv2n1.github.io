---

title: "tsql(1)"
name: "tsql"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tsql/"
description: "tsql – utility to test FreeTDS connections and queries"
---

<p><code>tsql</code> – utility to test FreeTDS connections and queries</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>tsql</code></td> <td>{<code>-S</code> <var>servername</var> [<code>-I</code> <var>interface</var>] | <code>-H</code> <var>hostname</var> [<code>-L</code>] [<code>-p</code> <var>port</var>]} [<code>-D</code> <var>dbname</var>] [<code>-U</code> <var>username</var>] [<code>-P</code> <var>password</var>] [<code>-o</code> <var>options</var>]</td> </tr>
</table><table> <tr> <td><code>tsql</code></td> <td><code>-C</code></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>tsql</code> is a FreeTDS diagnostic tool. It uses the TDS protocol to connect to a Sybase or Microsoft SQL Server, and lets the user issue queries. <code>tsql</code> does not use the FreeTDS client libraries. Instead, it uses only the lowest level library, libtds, to test the protocol implementation.</p>
<p><code>tsql</code> can be run in two ways, one which uses the freetds.conf and one which connects directly using the server's hostname and port. The <code>-H</code> and <code>-p</code> parameters are provided to let the user verify a server is listening on the named host and port. These parameters override any configuration files and environment variables. The <code>-S</code> parameter can be used to test the local configuration. FreeTDS will use freetds.conf (or equivalent) and environment variables in the normal way to determine the server's IP address and port. You can use <code>-I</code> to specify a filename, overriding FreeTDS's configuration file search algorithm.</p> <h2>OPTIONS</h2>
<dl> 
<dt><code>-S</code> <var>servername</var></dt> 
<dd>database server to which to connect.</dd> 
<dt><code>-D</code> <var>dbname</var></dt> 
<dd>database to use.</dd> 
<dt><code>-I</code> <var>interface</var></dt> 
<dd>freetds.conf or interfaces file describing servername.</dd> 
<dt><code>-H</code> <var>hostname</var></dt> 
<dd>DNS hostname of the server.</dd> 
<dt><code>-p</code> <var>port</var></dt> 
<dd>port at which SQL Server is listening.</dd> 
<dt><code>-U</code> <var>username</var></dt> 
<dd>database login name. If username is not provided, a domain login is attempted for TDS 7+ connections.</dd> 
<dt><code>-P</code> <var>password</var></dt> 
<dd>database password.</dd> 
<dt><code>-L</code></dt> 
<dd>list Microsoft server instances (with <code>-H</code>).</dd> 
<dt><code>-C</code></dt> 
<dd>print some of the compile-time configuration parameters.</dd> 
<dt><code>-o</code> <var>options</var></dt> 
<dd>apply the options specified to every command. <dl> 
<dt><code>-f</code></dt> 
<dd>No footer [result count]</dd> 
<dt><code>-h</code></dt> 
<dd>No header [titles]</dd> 
<dt><code>-t</code></dt> 
<dd>Print time</dd> 
<dt><code>-v</code></dt> 
<dd>Print version</dd> 
<dt><code>-q</code></dt> 
<dd>Quiet</dd> </dl> </dd> 
<dt><code>-a</code> <var>appname</var></dt> 
<dd>application name.</dd> 
<dt><code>-t</code> <var>colterm</var></dt> 
<dd>column terminator.</dd> 
<dt><code>-r</code> <var>rowterm</var></dt> 
<dd>row terminator.</dd> 
<dt><code>-r</code> <var>rowterm</var></dt> 
<dd>row terminator.</dd> 
<dt><code>-J</code> <var>charset</var></dt> 
<dd>character set.</dd> 
<dt><code>-v</code></dt> 
<dd>verbose mode.</dd>
</dl> <h2>NOTES</h2>
<p>If you can connect with ‘<code>tsql -S servername</code>’,your basic FreeTDS installation is working.</p>
<p>Typing ‘<code>exit</code>’,‘<code>quit</code>’,or ‘<code>bye</code>’ (or <code>^D</code>) exits <code>tsql</code>.</p>
<p>Typing ‘<code>version</code>’ displays the TDS protocol version.</p>
<p>Command batches may be separated with ‘<code>go</code>’ or ‘<code>GO</code>’.If ‘<code>GO</code>’ the version string is reported before executing the batch.</p>
<p>After prompting for the password (if not provided with <code>-P</code>), <code>tsql</code> will attempt to connect to the remote server. <code>tsql</code> displays a counter indicating the number of seconds elapsed during the connection attempt. Typically, <code>tsql</code> immediately responds with a ‘<code>1&gt;</code>’ prompt. If you see the counter (1, 2, 3, ...), most likely <code>tsql</code> is unable to connect to the indicated server.</p>
<p><code>tsql</code> is not a replacement for a complete isql such as sqsh (www.sqsh.org). If you have suggestions for ways to make <code>tsql</code> more useful as a diagnostic tool, please post them to the FreeTDS mailing list for consideration.</p> <h2>HISTORY</h2>
<p><code>tsql</code> first appeared in FreeTDS 0.60.</p> <h2>AUTHORS</h2>
<p>The <code>tsql</code> utility was written by Brian Bruns.</p> <h2>BUGS</h2>
<p>Several, to be sure, now that it's documented. :)</p>
