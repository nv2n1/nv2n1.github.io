---
title: "git-credential-cache--daemon(1)"
name: "git-credential-cache--daemon"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-credential-cache--daemon/"
description: "git-credential-cache--daemon – Temporarily store user credentials in memory"
---

<p>git-credential-cache--daemon – Temporarily store user credentials in memory</p> <h2>SYNOPSIS</h2>
<pre><code>git credential-cache--daemon [--debug] &lt;socket-path&gt;</code></pre><h2>DESCRIPTION</h2>
<p><br/>
<b>Note</b></p><p>You probably don’t want to invoke this command yourself; it is started automatically when you use <b><a href="/docs/linux/man/1-git-credential-cache/">git-credential-cache</a></b>(1).</p>
 <p>This command listens on the Unix domain socket specified by <i>&lt;socket-path&gt;</i> for <b>git-credential-cache</b> clients. Clients may store and retrieve credentials. Each credential is held for a timeout specified by the client; once no credentials are held, the daemon exits.</p>
<p>If the <b>--debug</b> option is specified, the daemon does not close its stderr stream, and may output extra diagnostics to it even after it has begun listening for clients.</p> <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p>
