---
title: "oidc-agent-service(1)"
name: "oidc-agent-service"
section: "1"
letter: "o"
url: "/docs/linux/man/1-oidc-agent-service/"
description: "oidc-agent-service – easily restart oidc-agent throughout a session"
---

<p>oidc-agent-service – easily restart oidc-agent throughout a session</p> <h2>SYNOPSIS</h2>
<pre><code>oidc-agent-service use | start | restart | restart-s | stop | kill</code></pre><h2>DESCRIPTION</h2>
<p>oidc-agent-service <b>--</b> Easily restart oidc-agent</p>
<dl> 
 
<dd>Commands:</dd>
</dl>
<dl> 
<dt>use</dt> 
<dd>Starts the agent, if agent is already running, reuses that agent</dd> 
<dt>start</dt> 
<dd>Starts the agent, fails if agent is already running</dd> 
<dt>restart</dt> 
<dd>Restarts the agent</dd> 
<dt>restart-s</dt> 
<dd>Restarts the agent, but does not print any output</dd> 
<dt>stop</dt> 
<dd>Stops the agent</dd> 
<dt>kill</dt> 
<dd>Stops the agent</dd>
</dl> <h2>FILES</h2>
<p>/tmp/oidc-agent-service/$UID/oidc-agent.pid</p>
<p>oidc-agent-service creates a symlink from this file to tha active agent's socket. The symlink is updated when the agent is restarted.</p>
<p>/etc/oidc-agent/oidc-agent-service.options</p>
<p>This file contains options to configure the behavior of oidc-agent-service, e.g. it can be used to configure the command line options with which the agent should be started. It is also used to disable Xsession integration.</p>
<p>$OIDCAGENTDIR/oidc-agent-service.options</p>
<p>User-space version of <b>/etc/oidc-agent/oidc-agent-service.options</b>. Any value specified in this file overwrite the value defined in the global version.</p> <h2>EXAMPLES</h2>
<pre>eval `oidc-agent-service use`</pre>
<p>Starts the agent</p>

<pre>eval `oidc-agent-service stop`</pre>
<p>Stops the agent</p>

<pre>eval `oidc-agent-service restart`</pre>
<p>Restarts the agent</p>

<pre>oidc-agent-service restart-s</pre>
<p>Restarts the agent without printing any information (silent mode).</p> <h2>SEE ALSO</h2>
<p>oidc-agent(1)</p>
<p>Low-traffic mailing list with updates such as critical security incidents and new releases: https://www.lists.kit.edu/sympa/subscribe/oidc-agent-user</p>
<p>Full documentation can be found at https://indigo-dc.gitbooks.io/oidc-agent/user/oidc-agent-service</p>
