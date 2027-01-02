---
title: "x2gomountdirs(8)"
name: "x2gomountdirs"
section: "8"
letter: "x"
url: "/docs/linux/man/8-x2gomountdirs/"
description: "x2gomountdirs – Share Client-Side Folder with X2Go Session"
---

<p>x2gomountdirs – Share Client-Side Folder with X2Go Session</p> <h2>SYNOPSIS</h2>
<pre><code>x2gomountdirs &lt;mount_type&gt; &lt;session_id&gt; &lt;username&gt; &lt;key_file&gt; &lt;dir1&gt; [&lt;dir2&gt; [&lt;dir3&gt; [...]]]</code></pre><h2>DESCRIPTION</h2>
<p><b>x2gomountdirs</b> mounts client-side folders or devices onto mountpoints that are accessible from within your remote X2Go session.</p>
<p><b>x2gomountdirs</b> is run with X2Go user privileges and normally issued by an X2Go client application.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><b>&lt;mount_type&gt;</b></dt> 
<dd>If the mount type is set to ,,dir'' then the client-side mount target is interpreted as a folder. If other, it is interpreted as a device.</dd> 
<dt><b>&lt;session_id&gt;</b></dt> 
<dd>The &lt;session_id&gt; is the unique identifier of the X2Go session that this command is run for.</dd> 
<dt><b>&lt;username&gt;</b></dt> 
<dd>The owner of session &lt;session_id&gt; is given as the &lt;username&gt; argument.</dd> 
<dt><b>&lt;key_file&gt;</b></dt> 
<dd>Location of a temporary private SSH key file (only valid for this command execution).</dd> 
<dt><b>&lt;dir1&gt; [&lt;dir2&gt; [&lt;dir3&gt; [...]]]</b></dt> 
<dd>A list of client-side folders or device mount points that shall be mounted for X2Go session &lt;session_id&gt;.</dd>
</dl> <h2>PERMISSIONS</h2>
<p>X2Go uses the fuse-based SSH filesystem (SSHFS) for sharing client-side file resources with X2Go sessions. Users that shall use X2Go folder sharing must be members of the X2Go server's ,,fuse'' POSIX group.</p> <h2>RETURN VALUES</h2>
<p><b>x2gomountdirs</b> returns some mount point information to stdout if the mounting process has been successful. The mount results are printed line-by-line. The individual lines must be interpreted as shown below:</p>
<p> <br/> line 01: dirs:&lt;local_path&gt;__REVERSESSH_PORT__&lt;sshfs_port&gt; <br/> line 02: ssh port:&lt;sshfs_port&gt; <br/> line 03: Host:&lt;client_ip&gt; <br/> line 04: User:&lt;user&gt; <br/> line 05: inserted, sshfs -o &lt;options&gt; \ <br/> &quot;&lt;user&quot;&gt;@&lt;client_ip&gt;:&quot;&lt;local_path&gt;&quot; \ <br/> &quot;&lt;server_path&gt;&quot; -p &lt;sshfs_port&gt; <br/> line 06: mount &lt;local_path&gt; ok <br/> line 07: fname: &lt;desktop_icon_name&gt;</p>
<p>If mounting of a client folder fails, either of the errors is returned (on stdout):</p>
<p> <br/> error 01: mounting of &lt;local_path&gt; failed <br/> error 02: insertion of &lt;local_path&gt; failed (already mounted?), not mounting</p>
<p>As exitcode <b>x2gomoundirs</b> always returns 0.</p> <h2>SEE ALSO</h2>
<p>x2goumount-session(8)</p> <h2>AUTHOR</h2>
<p>This manual has been written by Mike Gabriel &lt;mike.gabriel@das-netzwerkteam.de&gt; for the X2Go project (https://www.x2go.org).</p>
