---
title: "x2goruncommand(8)"
name: "x2goruncommand"
section: "8"
letter: "x"
url: "/docs/linux/man/8-x2goruncommand/"
description: "x2goruncommand – Launch Command inside an X2Go Session"
---

<p>x2goruncommand – Launch Command inside an X2Go Session</p> <h2>SYNOPSIS</h2>
<pre><code>x2goruncommand &lt;display&gt; &lt;agent_pid&gt; &lt;session_id&gt; &lt;command&gt; &lt;sound_system&gt; &lt;session_type&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>x2goruncommand</b> launches a(n X-based) command inside of a given X2Go session.</p>
<p><b>x2goruncommand</b> is run with X2Go user privileges and normally executed by an X2Go client application.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><b>&lt;display&gt;</b></dt> 
<dd>The X display number/port of the session this command is for.</dd> 
<dt><b>&lt;agent_pid&gt;</b></dt> 
<dd>The process ID (pid) of the x2goagent instance that the given session runs in.</dd> 
<dt><b>&lt;session_id&gt;</b></dt> 
<dd>The &lt;session_id&gt; is the unique identifier of the X2Go session that this command is intended for.</dd> 
<dt><b>&lt;command&gt;</b></dt> 
<dd>Execute command &lt;command&gt;. Full paths will be ignored, the command has to be in the server's $PATH. <p>Possible generic values for &lt;command&gt; are: WWWBROWSER, OFFICE, MAILCLIENT and TERMINAL.</p> </dd> 
<dt><b>&lt;sound_system&gt;</b></dt> 
<dd>Either of the possible sound systems supported by X2Go: pulse, esd, arts (obsolete) or none.</dd> 
<dt><b>&lt;session_type&gt;</b></dt> 
<dd>Allowed values for &lt;session_type&gt; are: D (desktop) and R (rootless).</dd>
</dl> <h2>RETURN VALUES</h2>
<p>By <b>x2goruncommand</b> nothing is reported on stdout or stderr.</p>
<p>As exitcode <b>x2goruncommand</b> always returns 0.</p> <h2>SEE ALSO</h2>
<p>x2gostartagent(8), x2goresume-session(8), x2gosuspend-session(8), x2goterminate-sessions(8)</p> <h2>AUTHOR</h2>
<p>This manual has been written by Mike Gabriel &lt;mike.gabriel@das-netzwerkteam.de&gt; for the X2Go project (https://www.x2go.org).</p>
