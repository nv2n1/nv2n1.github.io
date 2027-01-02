---
title: "x2golistmounts(8)"
name: "x2golistmounts"
section: "8"
letter: "x"
url: "/docs/linux/man/8-x2golistmounts/"
description: "x2golistmounts – List Mounted Shares for an X2Go Session"
---

<p>x2golistmounts – List Mounted Shares for an X2Go Session</p> <h2>SYNOPSIS</h2>
<pre><code>x2golistmounts [&lt;session_id&gt;]</code></pre><h2>DESCRIPTION</h2>
<p><b>x2golistmounts</b> returns a list of mounted client-side folders or devices for X2Go session <i>&lt;session_id&gt;</i>.</p>
<p>If this commands get evoked inside an X2Go session, the <i>&lt;session_id&gt;</i> parameter can be omitted (and the env var $X2GO_SESSION will be used instead).</p>
<p><b>x2golistmounts</b> is run with normal user privileges and it is used by X2Go clients to render a list of SSHFS mounts for a given X2Go sessions.</p> <h2>RETURN VALUES</h2>
<p>A line-by-line list of mounted shares is returned by <b>x2golistmounts</b>. Each line consists of two mount point attribute fields separated by the pipe symbol (,,|'').</p>
<p>The meanings of these mount point attributes are:</p>
<p> <br/> field 01: <i>&lt;sshfs_target_host_ip&gt;</i> <br/> field 02: <i>&lt;mount_point_path_on_server&gt;</i></p>
<p>As exitcode <b>x2golistmounts</b> always returns 0.</p> <h2>SEE ALSO</h2>
<p>x2gomountdirs(8), x2goumount-session(8)</p> <h2>AUTHOR</h2>
<p>This manual has been written by Mike Gabriel &lt;mike.gabriel@das-netzwerkteam.de&gt; for the X2Go project (https://www.x2go.org).</p>
