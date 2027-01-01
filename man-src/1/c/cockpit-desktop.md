---
title: "cockpit-desktop(1)"
name: "cockpit-desktop"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cockpit-desktop/"
description: "cockpit-desktop – Cockpit Desktop integration"
---

<p>cockpit-desktop – Cockpit Desktop integration</p> <h2>SYNOPSIS</h2>
<pre><code>cockpit-desktop URLPATH [SSH_HOST]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>cockpit-desktop</b> program provides secure access to Cockpit pages in an already running desktop session. It starts a web server (<b>cockpit-ws</b>) and a web browser in an isolated network namespace, and a <b><a href="/docs/linux/man/1-cockpit-bridge/">cockpit-bridge</a></b>(1) in the running user session.</p>
<p>This avoids having to log into Cockpit, and having to enable <b>cockpit.socket</b> system-wide. The network isolation ensures that no other user, and not even other processes in the user’s session, can access this local web server.</p>
<p><b>URLPATH</b> is the Cockpit page to open, i. e. the path component of Cockpit URLs. It is highly recommended to only open a <i>particular page frame</i> &lt;https://docs.cockpit-project.org/cockpit-guide/latest/guide/embedding.html&gt;, not the entire Cockpit navigation and menu. For example, the path /cockpit/@localhost/storage/index.html will open the Storage page. It is also possible to give abbreviated forms of urls, such as “/storage” or “/network/firewall”.</p>
<p><i>SSH_HOST</i> is an optional SSH remote host specification (<i>hostname</i> or <i>username@hostname</i>). If given, <b>cockpit-bridge</b> will be started on the remote host through <b><a href="/docs/linux/man/1-ssh/">ssh</a>(1)</b> instead, i. e. the Cockpit web browser will show that remote host. Note that this is more of an experimental/demo feature.</p> <h2>ENVIRONMENT</h2>
<p>The <b>BROWSER</b> environment variable specifies the browser command (and possibly options) that will be used to open the requested Cockpit page. If not set, <b>cockpit-desktop</b> attempts to use an internal minimalistic WebKit browser, and failing that, will attempt to detect some reasonable alternatives.</p> <h2>BUGS</h2>
<p>Please send bug reports to either the distribution bug tracker or the <i>upstream bug tracker</i> &lt;https://github.com/cockpit-project/cockpit/issues/new&gt;.</p> <h2>AUTHOR</h2>
<p>Cockpit has been written by many <i>contributors</i> &lt;https://github.com/cockpit-project/cockpit&gt;.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-cockpit-ws/">cockpit-ws</a></b>(8), <b><a href="/docs/linux/man/1-cockpit-bridge/">cockpit-bridge</a></b>(1)</p>
