---
title: "x2goumount-session(8)"
name: "x2goumount-session"
section: "8"
letter: "x"
url: "/docs/linux/man/8-x2goumount-session/"
description: "x2goumount-session – Unshare mounted Folders from X2Go Session"
---

<p>x2goumount-session – Unshare mounted Folders from X2Go Session</p> <h2>SYNOPSIS</h2>
<pre><code>x2goumount-session &lt;session_id&gt; [&lt;local_path_on_client&gt;]</code></pre><h2>DESCRIPTION</h2>
<p><b>x2goumount-session</b> is used to unshare client folders from X2Go session with session ID &lt;session_id&gt;. Shared folders have been previously mounted into the X2Go session by the <b>x2gomountdirs</b> command.</p>
<p><b>x2goumount-session</b> is run with X2Go user privileges and normally issued by an X2Go client application.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><b>&lt;session_id&gt;</b></dt> 
<dd>Unmount shared folder(s) as registered for X2Go session ID &lt;session_id&gt; in the X2Go session database.</dd> 
<dt><b>&lt;local_path_on_client&gt;</b></dt> 
<dd>Optionally, you can name a local path name (path name as found on the client-side) here. If given, only the named folder is unshared from the X2Go session &lt;session_id&gt;.</dd>
</dl>
<p>If this optional argument is omitted, then ALL session folders will be unshared (including spool folders for printing and MIME box).</p>  <h2>RETURN VALUES</h2>
<p>By <b>x2goumount-session</b> nothing is reported on stdout or stderr.</p>
<p>As exitcode <b>x2goumount-session</b> return 0 on successful an umount action. If there is a failure during unmounting a shared folder a non-zero exit code is returned.</p> <h2>SEE ALSO</h2>
<p>x2gomountdirs(8)</p> <h2>AUTHOR</h2>
<p>This manual has been written by Mike Gabriel &lt;mike.gabriel@das-netzwerkteam.de&gt; for the X2Go project (https://www.x2go.org).</p>
