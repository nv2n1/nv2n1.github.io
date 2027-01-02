---
title: "pam_turnstile(8)"
name: "pam_turnstile"
section: "8"
letter: "p"
url: "/docs/linux/man/8-pam_turnstile/"
description: "pam_turnstile – register user sessions in turnstiled(8)"
---

<p>pam_turnstile – register user sessions in <b>turnstiled</b>(8)</p> <h2>SYNOPSIS</h2>
<pre><code>pam_turnstile.so</code></pre><h2>DESCRIPTION</h2>
<p><b>pam_turnstile</b> registers user sessions with the main daemon, which allows them to be tracked.</p>
<p>It communicates with the daemon over its control socket. Upon login, it opens a connection to it, and this connection lasts for as long as the login lasts.</p>
<p>By keeping track of the connections, the daemon can be aware of the full lifetime of the session.</p>
<p>The login will only proceed in one of the following cases:</p>

<ul> <li>The daemon has replied with a success.</li> <li>The daemon has replied with a failure.</li> <li>The connection was closed.</li>
</ul>
<p>Upon success, the daemon will have already started all user services. If that is the case, it may also initialize some environment variables:</p>

<dl> 
<dt>1.</dt> 
<dd><i>$DBUS_SESSION_BUS_ADDRESS</i> is exported assuming 'RUNDIR/bus' exists and is a valid socket, where 'RUNDIR' is the runtime directory the daemon is potentially managing. The value of the environment variable becomes <i>unix:path=/path/to/bus</i>.</dd> 
<dt>2.</dt> 
<dd><i>$XDG_RUNTIME_DIR</i> is exported if the daemon's <i>manage_rundir</i> is enabled in the configuration.</dd>
</dl>
<p>Upon success, the module returns <i>PAM_SUCCESS</i>. In any other case, the module returns <i>PAM_SESSION_ERR</i>.</p> <h2>OPTIONS</h2>
<p>The module takes no options.</p>
