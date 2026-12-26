---

title: "git-remote-fd(1)"
name: "git-remote-fd"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-remote-fd/"
description: "git-remote-fd – Reflect smart transport stream back to caller"
---

<p>git-remote-fd – Reflect smart transport stream back to caller</p> <h2>SYNOPSIS</h2>
<pre><code>"fd::&lt;infd&gt;[,&lt;outfd&gt;][/&lt;anything&gt;]"
    (as URL)</code></pre><h2>DESCRIPTION</h2>
<p>This helper uses specified file descriptors to connect to a remote Git server. This is not meant for end users but for programs and scripts calling git fetch, push, or archive.</p>
<p>If only &lt;infd&gt; is given, it is assumed to be a bidirectional socket connected to a remote Git server (git-upload-pack, git-receive-pack, or git-upload-archive). If both &lt;infd&gt; and &lt;outfd&gt; are given, they are assumed to be pipes connected to a remote Git server (&lt;infd&gt; being the inbound pipe and &lt;outfd&gt; being the outbound pipe).</p>
<p>It is assumed that any handshaking procedures have already been completed (such as sending service request for git://) before this helper is started.</p>
<p>&lt;anything&gt; can be any string. It is ignored. It is meant for providing information to the user in the URL in case that URL is displayed in some context.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p>GIT_TRANSLOOP_DEBUG</p>
<p>If set, prints debugging information about various reads/writes.</p> <h2>EXAMPLES</h2>
<p><b>git</b> <b>fetch</b> <b>fd::17</b> <b>master</b></p>
<p>Fetch master, using file descriptor #17 to communicate with git-upload-pack.</p>
<p><b>git</b> <b>fetch</b> <b>fd::17/foo</b> <b>master</b></p>
<p>Same as above.</p>
<p><b>git</b> <b>push</b> <b>fd::7</b>,8 <b>master</b> (<b>as</b> <b>URL</b>)</p>
<p>Push master, using file descriptor #7 to read data from git-receive-pack and file descriptor #8 to write data to the same service.</p>
<p><b>git</b> <b>push</b> <b>fd::7</b>,8/bar <b>master</b></p>
<p>Same as above.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-gitremote-helpers/">gitremote-helpers</a></b>(7)</p> <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p>
