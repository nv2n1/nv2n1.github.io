---
title: "phosh-session(1)"
name: "phosh-session"
section: "1"
letter: "p"
url: "/docs/linux/man/1-phosh-session/"
description: "phosh-session – Session startup script for phosh"
---

<p>phosh-session - Session startup script for phosh</p> <h2>SYNOPSIS</h2>
<pre><code>phosh-session [OPTIONS...]</code></pre><h2>DESCRIPTION</h2>
<p><b>phosh-session</b> is the script to startup phosh including required components like the Wayland compositor <b>phoc</b> and an on screen keyboard like <b>stevia</b> or <b>squeekboard</b>. The script is rarely invoked by a user but rather activated by a display manager or systemd unit. However it's perfectly valid to e.g. log into a tty and run <b>phosh-session</b> to bring up phosh and needed components.</p> <h2>OPTIONS</h2> <dl> 
<dt><b><b>-h</b>, <b>--help</b></b></dt> 
<dd>Print help and exit</dd> 
<dt><b><b>--version</b></b></dt> 
<dd>Print version and exit</dd>
</dl><h2>CONFIGURATION FILES</h2>
<p>The session script looks at the following configuration files:</p> <ul> <li><b>/usr/share/phosh/phoc.ini</b>: Configuration passed to the compositor</li> <li><b>/etc/phosh/phoc.ini</b>: Used instead of the above if present</li>
</ul><h2>ENVIRONMENT VARIABLES</h2>
<p><b>phosh-session</b> honors the following environment variables:</p> <dl> 
<dt>•</dt> 
<dd><b>WLR_BACKENDS</b>: The backends the wlroots library should use when phoc launches. See &lt;https://gitlab.freedesktop.org/wlroots/wlroots/-/blob/master/docs/env_vars.md&gt;</dd>
</dl><p>For debugging purposes you can put environment variables into <b>~/.phoshdebug</b> which is read at session startup.</p> <h2>See also</h2>
<p><b>phosh(1)</b> <b>phoc(1)</b> <b>phoc.ini(5)</b> <b>phosh-osk-stevia(1)</b></p>
