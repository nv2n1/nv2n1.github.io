---
title: "chirp(1)"
name: "chirp"
section: "1"
letter: "c"
url: "/docs/linux/man/1-chirp/"
description: "chirp – command line tool providing explicit control of a Chirp server."
---

<p><b>chirp</b> - command line tool providing explicit control of a Chirp server.</p>
 <h2>SYNOPSIS</h2>
<pre><code>chirp [options] [hostname] [command]</code></pre><h2>DESCRIPTION</h2>
<p><b>chirp</b> is a tool to connect and manage a Chirp server in a similar way to an FTP client. <b>chirp</b> allows connecting to a Chirp server, copying files, and managing directories, auditing node etc...</p>
<p>Here are some important <b>chirp</b> commands:</p>

<ul> <li><b>open</b> <i>&lt;host&gt;</i> Connect to a Chirp server.</li> <li><b>close</b> Close connection to current Chirp server.</li> <li><b>get</b> <i>&lt;remotefile&gt;</i> [localfile] Copy a remote file to local storage.</li> <li><b>put</b> <i>&lt;localfile&gt;</i> [remotefile] Copy a local file to Chirp server.</li> <li><b>thirdput</b> <i>&lt;file&gt;</i> <i>&lt;3rdhost&gt;</i> <i>&lt;3rdfile&gt;</i> Copy a remote file to another Chirp server.</li> <li><b>getacl</b> <i>&lt;remotepath&gt;</i> Get acl of a remote file/directory.</li> <li><b>setacl</b> <i>&lt;remotepath&gt;</i> <i>&lt;user&gt;</i> <i>&lt;rwldax&gt;</i> Set acl for a remote file/directory.</li> <li><b>ls</b> [-la] [remotepath] List contents of a remote directory.</li> <li><b>mv</b> <i>&lt;oldname&gt;</i> <i>&lt;newname&gt;</i> Change name of a remote file.</li> <li><b>rm</b> <i>&lt;file&gt;</i> Delete a remote file.</li> <li><b>audit</b>	[-r] Audit current Chirp server.</li> <li><b>exit</b> Close connection and exit <b>Chirp</b>.  <p><b>chirp</b> also manages Chirp tickets for authentication purpose.</p>   </li> <li><b>ticket_create</b> [-o[utput] <i>&lt;ticket filename&gt;</i>] [-s[ubject] <i>&lt;subject/user&gt;</i>] [-d[uration] <i>&lt;duration&gt;</i>] [-b[its] <i>&lt;bits&gt;</i>] [[<i>&lt;directory&gt;</i> <i>&lt;acl&gt;</i>] ...] Creat a ticket</li> <li><b>ticket_create</b> [-o[utput] <i>&lt;ticket filename&gt;</i>] [-s[ubject] <i>&lt;subject/user&gt;</i>] [-d[uration] <i>&lt;duration&gt;</i>] [-b[its] <i>&lt;bits&gt;</i>] [[<i>&lt;directory&gt;</i> <i>&lt;acl&gt;</i>] ...] Creat a ticket</li> <li><b>ticket_register</b> <i>&lt;name&gt;</i> [<i>&lt;subject&gt;</i>] <i>&lt;duration&gt;</i> Manually register a ticket with multiple Chirp severs.</li> <li><b>ticket_delete</b> <i>&lt;name&gt;</i> Remove a ticket.</li> <li><b>ticket_list</b> <i>&lt;name&gt;</i> List registered tickets on a Chirp server.</li> <li><b>ticket_get</b> <i>&lt;name&gt;</i> Check status of a ticket.</li> <li><b>ticket_modify</b> <i>&lt;name&gt;</i> <i>&lt;directory&gt;</i> <i>&lt;aclmask&gt;</i> Modify a ticket.   </li>
</ul> <h2>OPTIONS</h2>
<dl> 
<dt><b> -a,--auth=<i>&lt;flag&gt;</i></b></dt> 
<dd>Enable authentication mode: unix, hostname, address, ticket, kerberos, or globus.</dd> 
<dt><b> -d,--debug=<i>&lt;flag&gt;</i></b></dt> 
<dd>Enable debugging for this subsystem.</dd> 
<dt><b> -i,--tickets=<i>&lt;files&gt;</i></b></dt> 
<dd>Comma-delimited list of tickets to use for authentication.</dd> 
<dt><b> -l,--verbose</b></dt> 
<dd>Long transfer information.</dd> 
<dt><b> -t,--timeout=<i>&lt;time&gt;</i></b></dt> 
<dd>Set remote operation timeout.</dd> 
<dt><b> -v,--version</b></dt> 
<dd>Show program version.</dd> 
<dt><b> -h,--help</b></dt> 
<dd>Show help text.   </dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>

<dl> 
<dt>•</dt> 
<dd>CHIRP_CLIENT_TICKETS Comma delimited list of tickets to authenticate with (same as -i).   </dd>
</dl> <h2>EXIT STATUS</h2>
<p>On success, returns zero. On failure, returns non-zero.</p>
 <h2>EXAMPLES</h2>
<p>To connect to a Chirp server using <b>chirp</b>:</p>

<dl> 
 
<dd> <pre>% chirp server1.somewhere.edu
chirp&gt; (enter more commands here)</pre> </dd>
</dl>
<p>To copy a single local file using <b>chirp</b>:</p>

<dl> 
 
<dd> <pre>% chirp server1.somewhere.edu put /tmp/mydata.dat /mydata/mydata.dat</pre> </dd>
</dl>
<p>To get a single remote file using <b>chirp</b>:</p>

<dl> 
 
<dd> <pre>% chirp server1.somewhere.edu get /mydata/mydata.dat /tmp/mydata.dat</pre> </dd>
</dl>
<p>To create a ticket using:</p>

<dl> 
 
<dd> <pre>% chirp server1.somewhere.edu get ticket_create -output myticket.ticket -subject unix:user -bits 1024 -duration 86400 / rl /foo rwl</pre> </dd>
</dl>
<p>To register a ticket with other Chirp servers:</p>

<dl> 
 
<dd> <pre>% chirp server2.somewhere.edu ticket_register myticket.ticket unix:user 86400</pre> </dd>
</dl>
<p>To delete a ticket:</p>

<dl> 
 
<dd> <pre>% chirp server1.somewhere.edu ticket_delete myticket.ticket</pre> </dd>
</dl>

 <h2>COPYRIGHT</h2>
<p>The Cooperative Computing Tools are Copyright (C) 2022 The University of Notre Dame. This software is distributed under the GNU General Public License. See the file COPYING for details.</p>
 <h2>SEE ALSO</h2>

<ul> <li><b>Cooperative Computing Tools Documentation</b></li> <li><b>Chirp User Manual</b></li> <li><b>chirp(1)</b> <b>chirp_status(1)</b> <b>chirp_fuse(1)</b> <b>chirp_get(1)</b> <b>chirp_put(1)</b> <b>chirp_stream_files(1)</b> <b>chirp_distribute(1)</b> <b>chirp_benchmark(1)</b> <b>chirp_server(1)</b>    </li>
</ul>
