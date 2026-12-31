---
title: "cockpit-ws(8)"
name: "cockpit-ws"
section: "8"
letter: "c"
url: "/docs/linux/man/8-cockpit-ws/"
description: "cockpit-ws – Cockpit web service"
---

<p>cockpit-ws – Cockpit web service</p> <h2>SYNOPSIS</h2>
<pre><code>cockpit-ws [--help] [--port PORT] [--address ADDRESS] [--no-tls] [--for-tls-proxy] [--local-ssh] [--local-session BRIDGE]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>cockpit-ws</b> program is the web service component used for communication between the browser application and various configuration tools and services like <b><a href="/docs/linux/man/1-cockpit-bridge/">cockpit-bridge</a></b>(1).</p>
<p>Users or administrators should never need to start this program as it automatically started by <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1) on boot up, through <b>cockpit-tls</b>(8).</p> <h2>TRANSPORT SECURITY</h2>
<p><b>cockpit-ws</b> is normally run behind the <b>cockpit-tls</b> TLS terminating proxy, and only deals with unencrypted HTTP by itself. But for backwards compatibility it can also handle TLS connections by itself when being run directly. For details how to configure certificates, please refer to the <b>cockpit-tls</b>(8) documentation.</p> <h2>TIMEOUT</h2>
<p>When started via <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1) then <b>cockpit-ws</b> will exit after 90 seconds if nobody logs in, or after the last user is disconnected.</p> <h2>OPTIONS</h2>
<p><b>--help</b></p>
<p>Show help options.</p>
<p><b>--port</b> <i>PORT</i></p>
<p>Serve HTTP requests <i>PORT</i> instead of port <b>9090</b>. Usually Cockpit is started on demand by <b>systemd</b> socket activation, and this option has no effect. Update the <b>ListenStream</b> directive <b>cockpit.socket</b> file in the usual <b>systemd</b> manner.</p>
<p><b>--address</b> <i>ADDRESS</i></p>
<p>Bind to address <i>ADDRESS</i> instead of binding to all available addresses. Usually Cockpit is started on demand by <b>systemd</b> socket activation, and this option has no effect. In that case, update the <b>ListenStream</b> directive in the <b>cockpit.socket</b> file in the usual <b>systemd</b> manner.</p>
<p><b>--no-tls</b></p>
<p>Disable http to https redirection.</p>
<p><b>--for-tls-proxy</b></p>
<p>Tell <b>cockpit-ws</b> that it is running behind a local reverse proxy that does the TLS termination. Then Cockpit puts https:// URLs into the default <b>Content-Security-Policy</b>, and accepts only https:// origins, instead of http: ones by default. However, if <b>Origins</b> is set in the <b><a href="/docs/linux/man/5-cockpit-conf/">cockpit.conf</a></b>(5) configuration file, it will override this default.</p>
<p><b>--local-ssh</b></p>
<p>Normally <b>cockpit-ws</b> uses <b>cockpit-session</b> and PAM to authenticate the user and start a user session. With this option enabled, it will instead authenticate via SSH at <b>127.0.0.1</b> port <b>22</b>.</p>
<p><b>--local-session</b> <i>BRIDGE</i></p>
<p>Skip all authentication and <b>cockpit-session</b>, and launch the <b>cockpit-bridge</b> specified in <i>BRIDGE</i> in the local session. If the <i>BRIDGE</i> is specified as - then expect an already running bridge that is connected to stdin and stdout of this <b>cockpit-ws</b> process. This allows the web server to run as any unprivileged user in an already running session.</p><p>This mode implies <b>--no-tls</b>, thus you need to use http:// URLs with this.</p> 
<p><br/>
<b>Warning</b></p><p>With <b>--local-session</b> <i>BRIDGE</i>, you <i>have to isolate the opened TCP port</i> somehow <br/> (for example in a network namespace), otherwise all other users (or even remote machines if the port is not just listening on localhost) can access the session!</p>
 <h2>ENVIRONMENT</h2>
<p>The <b>cockpit-ws</b> process will use the <b>XDG_CONFIG_DIRS</b> environment variable from the <i>XDG</i> &lt;https://specifications.freedesktop.org/basedir-spec/basedir-spec-latest.html&gt; basedir spec&quot; to find its <b><a href="/docs/linux/man/5-cockpit-conf/">cockpit.conf</a></b>(5) configuration file.</p>
<p>In addition the <b>XDG_DATA_DIRS</b> environment variable from the <i>XDG</i> &lt;https://specifications.freedesktop.org/basedir-spec/basedir-spec-latest.html&gt; basedir spec&quot; can be used to override the location to serve static files from. These are the files that are served to a non-logged in user.</p> <h2>BUGS</h2>
<p>Please send bug reports to either the distribution bug tracker or the <i>upstream bug tracker</i> &lt;https://github.com/cockpit-project/cockpit/issues/new&gt;.</p> <h2>AUTHOR</h2>
<p>Cockpit has been written by many <i>contributors</i> &lt;https://github.com/cockpit-project/cockpit&gt;.</p> <h2>SEE ALSO</h2>
<p><b>cockpit-tls</b>(8) , <b><a href="/docs/linux/man/5-cockpit-conf/">cockpit.conf</a></b>(5) , <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1)</p>
