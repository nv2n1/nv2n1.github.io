---
title: "x2gostartagent(8)"
name: "x2gostartagent"
section: "8"
letter: "x"
url: "/docs/linux/man/8-x2gostartagent/"
description: "x2gostartagent – Start a New X2Go Session"
---

<p>x2gostartagent – Start a New X2Go Session</p> <h2>SYNOPSIS</h2>
<pre><code>x2gostartagent &lt;geometry&gt; \
&lt;link_quality&gt; \
&lt;nx_pack_meth&gt; \
&lt;cache_type+dpi&gt; \
&lt;kblayout&gt; \
&lt;kbtype&gt; \
&lt;setkbd&gt; \
&lt;session_type&gt; \
&lt;command&gt; \
&lt;clipboardmode&gt; \</code></pre><h2>DESCRIPTION</h2>
<p><b>x2gostartagent</b> coordinates the startup process of a new X2Go session. It expects quite a list of parameters, all of which are obligatory.</p>
<p><b>x2gostartagent</b> is run with X2Go user privileges and normally executed by an X2Go client application.</p> <h2>ARGUMENTS</h2>
<dl> 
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
<dt><i>&lt;session_type&gt;</i></dt> 
<dd>Allowed values for &lt;session_type&gt; are: D (desktop), R (rootless) or S (shadow session, X2Go desktop sharing).</dd> 
<dt><i>&lt;command&gt;</i></dt> 
<dd>The command given by the &lt;command&gt; argument is only used to create the session ID for this new X2Go session. The actual execution of a command is handled by <b>x2goruncommand</b>.</dd> 
<dt><i>&lt;clipboardmode&gt;</i></dt> 
<dd>The session's clipboard mode. Possible values: both, server, client, none. Allows one to configure clipboard security per session via the connecting X2Go client. If the clipboard parameter is set server-side in /etc/x2go/x2goagent.options, then that value will override client-side settings.</dd>
</dl> <h2>RETURN VALUES</h2>
<p>A list of session attributes is returned after successful session startup. Session attributes will be presented on a line-by-line basis:</p>
<p> <br/> field 01: <i>&lt;X_display_number&gt;</i> <br/> field 02: <i>&lt;session_cookie_hash&gt;</i> <br/> field 03: <i>&lt;agent_pid&gt;</i> <br/> field 04: <i>&lt;session_id&gt;</i> <br/> field 05: <i>&lt;graphics_port&gt;</i> <br/> field 06: <i>&lt;sound_port&gt;</i> <br/> field 07: <i>&lt;sshfs_port&gt;</i> <br/> field 08: <i>&lt;tekictrl_port&gt;</i> (if Telekinesis is available/enabled) <br/> field 09: <i>&lt;tekidata_port&gt;</i> (if Telekinesis is available/enabled)</p>
 <h2>NX COMPRESSION METHODS</h2>
<p>As NX compression methods (<i>&lt;link-quality&gt;</i> argument) the following values are possible. The % character must be replaced by a digit 0-9.</p>
<p>nopack, 8, 64, 256, 512, 4k, 32k, 64k, 256k, 2m, 16m 256-rdp, 256-rdp-compressed, 32k-rdp, 32k-rdp-compressed, 64k-rdp 64k-rdp-compressed, 16m-rdp, 16m-rdp-compressed rfb-hextile, rfb-tight, rfb-tight-compressed 8-tight, 64-tight, 256-tight, 512-tight, 4k-tight, 32k-tight 64k-tight, 256k-tight, 2m-tight, 16m-tight 8-jpeg-%, 64-jpeg, 256-jpeg, 512-jpeg, 4k-jpeg, 32k-jpeg 64k-jpeg, 256k-jpeg, 2m-jpeg, 16m-jpeg-% 8-png-jpeg-%, 64-png-jpeg, 256-png-jpeg, 512-png-jpeg, 4k-png-jpeg 32k-png-jpeg, 64k-png-jpeg, 256k-png-jpeg, 2m-png-jpeg, 16m-png-jpeg-% 8-png-%, 64-png, 256-png, 512-png, 4k-png 32k-png, 64k-png, 256k-png, 2m-png, 16m-png-% 16m-rgb-%, 16m-rle-%</p> <h2>SEE ALSO</h2>
<p>x2goruncommand(8), x2goresume-session(8), x2gosuspend-session(8), x2goterminate-session(8)</p> <h2>AUTHOR</h2>
<p>This manual has been written by Mike Gabriel &lt;mike.gabriel@das-netzwerkteam.de&gt; for the X2Go project (https://www.x2go.org).</p>
