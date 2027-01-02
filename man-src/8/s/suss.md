---
title: "suss(8)"
name: "suss"
section: "8"
letter: "s"
url: "/docs/linux/man/8-suss/"
description: "suss – Simple User Session Service; a simple turnstile backend."
---

<p>suss – Simple User Session Service; a simple turnstile backend.</p> <h2>SYNOPSIS</h2>
<p>Implements the turnstiled(8) backend API:</p><p>suss run fifo srvdir confdir suss ready string suss stop runpid</p><h2>DESCRIPTION</h2>
<p><b>suss</b> is a <i>turnstiled(8)</i> backend for starting user session services by executing scripts and binaries found in any <i>$USER_SESSION_PATH</i> directories (e.g. <i>$HOME/.user_session.d:/etc/user_session.d</i>). These are run when a user first logs in to a host, and then stopped when the user's last login ends.</p>
<p>Longer running services should be run as asynchronous background processes whilst retaining the current session ID. The service startup scripts (or binaries) must return directly after carrying out fast setup actions and/or spawning background services</p>
<p>Upon the user's final logout, <b>suss</b> ensures that all services with the same session ID are terminated by means of the successive signals TERM and KILL.</p>
<p>If several executables with the same filename are found in <i>$USER_SESSION_PATH</i>, only the first is used. A user could employ this to override a service installed system-wide.</p> <h3>Restarting Services</h3>
<p>The <b>suss</b> backend also handles signals HUP and TERM itself by terminating all running services (of its session ID) before exiting. <i>turnstiled(8)</i> will then restart the <b>suss</b> service manager anew for a new start of the user session services.</p>
<p>Note that service control startup filenames consist entirely of ASCII uppercase and lowercase letters, digits, underscore, full-stop (period), hyphen (minus) or plus. Filenames with other characters are silently ignored, as are any sub directories (regardless of their names) and all non-executable files.</p>
<p>One may therefore, for instance, disable a service by making it non-executable. If then <b>suss</b> is sent a HUP signal, it will terminate all currently running services, including the ones just disabled, and subsequently restart only those that are still enabled.</p> <h2>EXAMPLES</h2>
<p>The following are examples of session service startup scripts for running a long term service, &quot;myservice&quot;.</p> <h3>Simple Non-Repeating Session Action</h3>
<p>This example illustrates a control script for a simple non-repeating &quot;myservice&quot; service.</p>

<p>#!/bin/sh
<br/>
myaction &amp;
<br/>
true</p>
<p>Note that if the &quot;myservice service is indeed simple and known to terminate quickly in all circumstances, then it might not need a service control script at all, but could be installed either directly or with a symbolic link in the <i>$HOME/user_session.d/</i> directory.</p> <h3>Simple, Uncontrolled Repetition</h3>
<p>This example illustrates a simple, uncontrolled repetition of a &quot;myservice&quot;, which merely re-runs the service repeatedly, should it exit:</p>

<p>#!/bin/sh
<br/>
while true ; do myservice ; done &amp;
<br/>
true</p> <h3>Daemon Based Repetition</h3>
<p>This example illustrates using <i>daemon(1)</i> for a more controlled repetition of the &quot;myservice&quot; service, where the service is re-run repeatedly under <i>daemon(1)</i> control, should it exit:</p>

<p>#!/bin/sh
<br/>
daemon -f -r -- myservice &amp;
<br/>
true</p> <h3>Propagating Environment Variables</h3>
<p>If the user service script needs to set variables in the user's environment, add this fragment to <i>$HOME/.profile</i>:</p>

<p>[ -r &quot;$XDG_RUNTIME_DIR/profile&quot; ] &amp;&amp; . &quot;$XDG_RUNTIME_DIR/profile</p>
<p>and append the export to <i>$XDG_RUNTIME_DIR/profile</i> in the user service script:</p>

<p>#!/bin/sh
<br/>
SSH_AUTH_SOCK=$XDG_RUNTIME_DIR/openssh_agent
<br/>
ssh-agent -D -a $SSH_AUTH_SOCK &amp;
<br/>
echo &quot;export SSH_AUTH_SOCK=$SSH_AUTH_SOCK&quot; &gt;&gt; $XDG_RUNTIME_DIR/profile</p> <h2>CONFIGURATION</h2>
<p><b>suss</b> uses a configuration file named <b>suss.conf</b> in the <i>turnstiled(8)</i> backend configuration directory. This file is a POSIX sh fragment that gets sourced into <b>suss</b> on demand.</p>
<p>Currently the only configuration is for <i>$USER_SESSION_PATH</i> which nominates the (colon separated) directories for user session service start programs.</p> <h2>CONTRIBUTORS</h2>
<p>Mark Hindley &lt;mark@hindley.org.uk&gt; <br/> Ralph Ronnquist &lt;rrq@rrq.au&gt;</p>
