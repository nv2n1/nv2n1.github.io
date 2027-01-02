---
title: "x2golistsessions(8)"
name: "x2golistsessions"
section: "8"
letter: "x"
url: "/docs/linux/man/8-x2golistsessions/"
description: "x2golistsessions – List Available X2Go Sessions for User"
---

<p>x2golistsessions – List Available X2Go Sessions for User</p> <h2>SYNOPSIS</h2>
<pre><code>x2golistsessions [&lt;server_hostname&gt;|--all-servers]</code></pre><h2>DESCRIPTION</h2>
<p><b>x2golistsessions</b> returns a list of running or suspended X2Go sessions for X2Go server <i>&lt;server_hostname&gt;</i>. If no server hostname is given at the command line, the session list query runs for the local system.</p>
<p><b>x2golistsessions</b> is run with normal user privileges and it is used by X2Go clients to render a list of available X2Go sessions.</p> <h2>X2GO CLUSTER MODE</h2>
<p>If <b>x2golistsessions</b> is executed with the <i>--all-servers</i> option then the central database of your X2Go cluster is queried for running/suspended sessions belonging to the user executing this command. These sessions may be active on any of the X2Go servers within your cluster.</p> <h2>RETURN VALUES</h2>
<p>A line-by-line list of available X2Go sessions. Each line consists of several session attribute fields separated by the pipe symbol (,,|'').</p>
<p>The meaning of the session attributes of each output line are shown below:</p>
<p> <br/> field 01: <i>&lt;agent_pid&gt;</i> <br/> field 02: <i>&lt;session_id&gt;</i> <br/> field 03: <i>&lt;port&gt;</i> <br/> field 04: <i>&lt;host&gt;</i> <br/> field 05: <i>&lt;state&gt;</i> <br/> field 06: <i>&lt;init_time&gt;</i> <br/> field 07: <i>&lt;session_cookie&gt;</i> <br/> field 08: <i>&lt;client_ip&gt;</i> <br/> field 09: <i>&lt;gr_port&gt;</i> <br/> field 10: <i>&lt;snd_port&gt;</i> <br/> field 11: <i>&lt;last_time&gt;</i> <br/> field 12: <i>&lt;user&gt;</i> <br/> field 13: <i>&lt;age_in_secs&gt;</i> <br/> field 14: <i>&lt;sshfs_port&gt;</i> <br/> field 15: <i>&lt;tekictrl_port&gt;</i> (if Telekinesis is available/enabled) <br/> field 15: <i>&lt;tekidata_port&gt;</i> (if Telekinesis is available/enabled)</p>

<p>As exitcode <b>x2golistsessions</b> always returns 0.</p> <h2>SEE ALSO</h2>
<p>x2golistsessions_root(8), x2golistdesktops(8), x2goresume-session(8), x2gosuspend-session(8), x2goterminate-session(8)</p> <h2>AUTHOR</h2>
<p>This manual has been written by Mike Gabriel &lt;mike.gabriel@das-netzwerkteam.de&gt; for the X2Go project (https://www.x2go.org).</p>
