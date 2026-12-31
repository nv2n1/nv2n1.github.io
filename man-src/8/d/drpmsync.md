---
title: "drpmsync(8)"
name: "drpmsync"
section: "8"
letter: "d"
url: "/docs/linux/man/8-drpmsync/"
description: "drpmsync – sync a file tree with deltarpms"
---

<p>drpmsync – sync a file tree with deltarpms</p>
 <h2>SYNOPSIS</h2>
<pre><code>drpmsync [-c config] [source] dir
drpmsync [-s|-S] serverconfig
cgi-bin/drpmsync</code></pre><h2>DESCRIPTION</h2>
<p>Drpmsync keeps a local file system tree in sync with a remote one. Its intended use is to work with rpm trees; the deltarpm technology can only save bandwidth if rpms get transmitted. Please use the rsync program for normal file trees.</p>
<p>Drpmsync can run in two modes: as a client it connects to a server, receives a file list and brings the tree up to date, as a server it answers incoming requests and transmits files and rpms.</p>
 <h2>CLIENT MODE</h2>
<p>In this mode drpmsync updates the tree in <i>dir</i>. It opens the configuration file <i>dir</i><b>/drpmsync/config</b> to get information about which server to use and other settings. You can specify a different configuration file with the <b>-c</b> option. The following settings are understood (the default for the boolean settings is false):</p>
<p><b>source:</b> <i>server1</i> <i>server2</i>...</p>
<p>This is a list of servers to connect to. Drpmsync advances through this list until a working server is found. If a source is specified on the command line it is used instead of the one from the configuration. The syntax for the server entries is &quot;<i>host</i>[<b>:</b><i>port</i>]/<i>tree</i>&quot;.</p>
<p><b>log:</b> <i>logfile</i></p>
<p>Specifies the name of a logfile. If the name does not start with a slash, <i>dir</i><b>/drpmsync/</b> is prepended to it.</p>
<p><b>generate_deltas:</b> <b>true|false</b></p>
<p>Controls whether drpmsync generates a delta if it receives a new version of a rpm and the server doesn't provide a delta. This is only useful if the local tree is also exported to other clients via a local drpmsync server.</p>
<p><b>generate_delta_compression:</b> <i>comp</i></p>
<p>This parameter is forwarded to the makedeltarpm program when creating deltas. An example would be <b>gzip,gzip</b>.</p>
<p><b>keep_deltas:</b> <b>true|false</b></p>
<p>Tell drpmsync to save received or freshly created deltas to the <i>dir</i><b>/drpmsync/delta</b> directory. Automatically true if <b>generate_deltas</b> or <b>keep_uncombined</b> is set to true.</p>
<p><b>keep_uncombined:</b> <b>true|false</b></p>
<p>This tells drpmsync to request uncombined deltas from the server instead of a precombined single delta. This makes sense if you re-export the tree and want to maximize the number of versions your clients can update from.</p>
<p><b>always_get_rpm:</b> <b>true|false</b></p>
<p>Configures whether drpmsync should request that the full rpm is always sent along with the delta. Only makes sense if you have a fast network connection so that applydeltarpm takes longer than transmitting the full rpm.</p>
<p><b>deltarpmpath:</b> <i>path</i></p>
<p>Sets the directory where drpmsync searches for the deltarpm programs. The default is to search the <b>$PATH</b> variable.</p>
 <h2>SERVER MODE</h2>
<p>Drpmsync can either work as CGI script or as a standalone server. CGI script mode is automatically selected if the <b>REQUEST_METHOD</b> environment variable is set. In this mode drpmsync expects the <b>DRPMSYNC_CONFIG</b> environment variable to contain the path to a server config file. For apache you can set this with the <b>SetEnv</b> directive.</p>
<p>Standalone mode is selected with the <b>-s</b> or <b>-S</b> option. In this mode the server configuration must be specified as an argument to the drpmsync program. The <b>-s</b> option makes the drpmsync program background itself and exit right away, while <b>-S</b> keeps the server in the foreground.</p>
<p>The server configuration can contain the following settings:</p>
<p><b>allow:</b> <i>pattern1</i> <i>pattern2</i>... <br/> <b>deny:</b> <i>pattern1</i> <i>pattern2</i>...</p>
<p>This provides the access control for the server. <i>pattern</i> can either be a simple glob pattern (only <b>*</b> is supported) or it can be a full regular expression if it is written as <b>/RE/</b>. The regular expression is automatically anchored at the start and the end. Examples are <b>10.10.*</b> or <b>/10\.10\..*/</b> If either the numerical ip address or the domain name of the client matches any entry of the deny list, access is forbidden. Otherwise the allow list is searched for a match. If none is found, access is also denied. The default setting for both lists is empty, so you have to provide an allow list to allow access for the clients.</p>
<p><b>log:</b> <i>logfile</i></p>
<p>Specifies the path of a logfile.</p>
<p><b>no_combine:</b> <b>true|false</b></p>
<p>If this setting is true the server does not combine deltarpms. This increases the amount of data that has to be transferred but reduces the processor load on the server.</p>
<p><b>tree:</b> <i>external_path</i> <i>internal_path</i></p>
<p>This statements exports the tree located at <i>internal_path</i> to the clients as directory <i>external_path</i>. All of the above settings are saved as settings of this particular tree, so different trees can use different configurations. This also means that the configuration directives of a tree must be above the <b>tree</b> statement.</p>

<p>The following settings are global and only needed for standalone mode:</p>
<p><b>serverlog:</b> <i>logfile</i></p>
<p>Specifies the path of a logfile used for logging server events.</p>
<p><b>servername:</b> <i>hostname</i>[:<i>port</i>]</p>
<p>The name of the server. If <i>hostname</i> is empty, the fully qualified domain name is used instead. The port defaults to port 80.</p>
<p><b>serveraddr:</b> <i>addr</i></p>
<p>This address is used for binding the server's socket. If not specified, connections can come from any interface.</p>
<p><b>serveruser:</b> <i>user</i> <br/> <b>servergroup:</b> <i>group</i></p>
<p>Configures the user and group the servers swicthes to after binding the socket to the desired port. Examples are <b>nobody</b> or <b>wwwrun</b>.</p>
<p><b>maxclients:</b> <i>num</i></p>
<p>This settings limits the maximum number of concurrent connections to <i>num</i>. The default value is 10 connections.</p>
<p><b>deltarpmpath:</b> <i>path</i></p>
<p>Sets the directory where drpmsync searches for the deltarpm programs. The default is to search the <b>$PATH</b> variable.</p>
 <h2>FILES</h2>
<dl> 
<dt><i>dir</i>/drpmsync/deltas</dt> 
<dd>directory used to store the deltas</dd> 
<dt><i>dir</i>/drpmsync/lock</dt> 
<dd>lock used to serialize syncrpm calls</dd> 
<dt><i>dir</i>/drpmsync/wip</dt> 
<dd>temporary storing space for the transmitted objects</dd> 
<dt><i>dir</i>/drpmsync/cache</dt> 
<dd>md5sum cache to speed up the calculation of the tree state</dd> 
<dt><i>dir</i>/drpmsync/timstamp</dt> 
<dd>contains the time of the last finished sync and the last time the remote tree state was requested.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-makedeltarpm/">makedeltarpm</a></b>(8), <b><a href="/docs/linux/man/8-combinedeltarpm/">combinedeltarpm</a></b>(8), <b><a href="/docs/linux/man/8-applydeltarpm/">applydeltarpm</a></b>(8),</p>
 <h2>AUTHOR</h2>
<p>Michael Schroeder &lt;mls@suse.de&gt;</p>
