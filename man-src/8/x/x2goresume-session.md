---
title: "x2goresume-session(8)"
name: "x2goresume-session"
section: "8"
letter: "x"
url: "/docs/linux/man/8-x2goresume-session/"
description: "x2goresume-session – Resume X2Go Session"
---

<p>x2goresume-session – Resume X2Go Session</p> <h2>SYNOPSIS</h2>
<pre><code>x2goresume-session &lt;session_id&gt; \
&lt;geometry&gt; \
&lt;link_quality&gt; \
&lt;nx_pack_meth&gt; \
&lt;kblayout&gt; \
&lt;kbtype&gt; \
&lt;setkbd&gt; \
&lt;clipboardmode&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>x2goresume-session</b> resumes the suspended session with session ID <i>&lt;session_id&gt;</i>.</p>
<p>This command is normally issued by an X2Go client application with X2Go user privileges.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>&lt;session_id&gt;</i></dt> 
<dd>The session ID (or session name) of the suspend session that is to be resumed.</dd> 
<dt><i>&lt;geometry&gt;</i></dt> 
<dd>Session window size on screen (allowed values: &lt;width&gt;x&lt;height&gt; or fullscreen).</dd> 
<dt><i>&lt;link_quality&gt;</i></dt> 
<dd>Any value out of: modem, isdn, adsl, wan or lan.</dd> 
<dt><i>&lt;nx_pack_method&gt;</i></dt> 
<dd>NX compression method (see below for possible values).</dd> 
<dt><i>&lt;cache_type+dpi&gt;</i></dt> 
<dd>Cache type and color depth for X2Go session window. The most common value is: unix-kde-depth_24 where ,,24'' is the color depth in bit.</dd> 
<dt><i>&lt;kblayout&gt;</i></dt> 
<dd>Keyboard layout (e.g. us, de, etc.).</dd> 
<dt><i>&lt;kbtype&gt;</i></dt> 
<dd>Keyboard type/model (e.g. pc105/us).</dd> 
<dt><i>&lt;setkbd&gt;</i></dt> 
<dd>Force setting keyboard layout and type within the X2Go session on startup. Values: 0 or 1.</dd> 
<dt><i>&lt;clipboardmode&gt;</i></dt> 
<dd>The session's clipboard mode. Possible values: both, server, client, none. Allows one to configure clipboard security per session via the connecting X2Go client. If the clipboard parameter is set server-side in /etc/x2go/x2goagent.options, then that value will override client-side settings.</dd>
</dl> <h2>RETURN VALUES</h2>
<p><b>x2goresume-session</b> reports to stderr if resuming of session <i>&lt;session_id&gt;</i> failed. This very probably means that the session's X agent has died, so the session <i>&lt;session_id&gt;</i> will be marked as finished in the X2Go session database.</p>
<p>If everything works out well, a list of session attributes is returned after successful session resumption. Session attributes will be presented on a line-by-line basis:</p>
<p> <br/> field 01: <i>&lt;graphics_port&gt;</i> <br/> field 02: <i>&lt;sound_port&gt;</i> <br/> field 03: <i>&lt;sshfs_port&gt;</i> <br/> field 04: <i>&lt;tekictrl_port&gt;</i> (if Telekinesis is available/enabled) <br/> field 04: <i>&lt;tekidata_port&gt;</i> (if Telekinesis is available/enabled)</p>

<p>As exitcode <b>x2goresume-session</b> always returns 0.</p> <h2>SEE ALSO</h2>
<p>x2gostartagent(8), x2goruncommand(8), x2gosuspend-session(8), x2goterminate-session(8)</p> <h2>AUTHOR</h2>
<p>This manual has been written by Mike Gabriel &lt;mike.gabriel@das-netzwerkteam.de&gt; for the X2Go project (https://www.x2go.org).</p>
