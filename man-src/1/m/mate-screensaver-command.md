---

title: "mate-screensaver-command(1)"
name: "mate-screensaver-command"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mate-screensaver-command/"
description: "mate-screensaver-command – controls MATE screensaver"
---

<p>mate-screensaver-command – controls MATE screensaver</p> <h2>SYNOPSIS</h2>
<pre><code>mate-screensaver-command [OPTION...]</code></pre><h2>DESCRIPTION</h2>
<p>mate-screensaver-command is a tool for controlling an already running instance of mate-screensaver.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--exit</b></dt> 
<dd>Causes the screensaver to exit gracefully</dd> 
<dt><b>-q, --query</b></dt> 
<dd>Query the state of the screensaver</dd> 
<dt><b>-t, --time</b></dt> 
<dd>Query the length of time the screensaver has been active</dd> 
<dt><b>-l, --lock</b></dt> 
<dd>Tells the running screensaver process to lock the screen immediately</dd> 
<dt><b>-u, --unlock</b></dt> 
<dd>Tells the running screensaver process to unlock the screen immediately</dd> 
<dt><b>-c, --cycle</b></dt> 
<dd>If the screensaver is active then switch to another graphics demo</dd> 
<dt><b>-a, --activate</b></dt> 
<dd>Turn the screensaver on (blank the screen)</dd> 
<dt><b>-d, --deactivate</b></dt> 
<dd>If the screensaver is active then deactivate it (un-blank the screen)</dd> 
<dt><b>-p, --poke</b></dt> 
<dd>Poke the running screensaver to simulate user activity</dd> 
<dt><b>-i, --inhibit</b></dt> 
<dd>Inhibit the screensaver from activating. Command blocks while inhibit is active.</dd> 
<dt><b>-n, --application-name</b></dt> 
<dd>The calling application that is inhibiting the screensaver</dd> 
<dt><b>-r, --reason</b></dt> 
<dd>The reason for inhibiting the screensaver</dd> 
<dt><b>-V, --version</b></dt> 
<dd>Version of this application</dd>
</dl> <h2>AUTHORS</h2>
<p><b>This manual page was originally written by Sven Arvidsson &lt;sa@whiz.se&gt; for gnome-screensaver-command.</b></p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-mate-screensaver/">mate-screensaver</a></b>(1)</p>
