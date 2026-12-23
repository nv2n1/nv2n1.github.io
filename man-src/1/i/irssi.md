---

title: "irssi(1)"
name: "irssi"
section: "1"
letter: "i"
url: "/docs/linux/man/1-irssi/"
description: "irssi – a modular IRC client for UNIX"
---

<p>Irssi – a modular IRC client for UNIX</p> <h2>SYNOPSIS</h2>
<pre><code>irssi [--config=PATH] [--home=PATH] [-dv!?] [-c server] [-p
    port] [-n nickname] [-w password] [-h hostname]</code></pre><h2>DESCRIPTION</h2>
<p><b>Irssi</b> is a modular Internet Relay Chat client; it is highly extensible and very secure. Being a fullscreen, termcap based client with many features, <b>Irssi</b> is easily extensible through scripts and modules.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--config=</b><i>FILE</i></dt> 
<dd>use <i>FILE</i> instead of ~/.irssi/config</dd> 
<dt><b>--home=</b><i>PATH</i></dt> 
<dd><i>PATH</i> specifies the home directory of Irssi; default is <b>~/.irssi</b></dd> 
<dt><b>-c, --connect=</b><i>SERVER</i></dt> 
<dd>connect to <i>SERVER</i></dd> 
<dt><b>-w, --password=</b><i>PASSWORD</i></dt> 
<dd>use <i>PASSWORD</i> for authentication.</dd> 
<dt><b>-p, --port=</b><i>PORT</i></dt> 
<dd>automatically connect to <i>PORT</i> on server.</dd> 
<dt><b>-!, --noconnect</b></dt> 
<dd>disable autoconnecting of servers</dd> 
<dt><b>-n, --nick=</b><i>NICKNAME</i></dt> 
<dd>specify <i>NICKNAME</i> as your nick</dd> 
<dt><b>-h, --hostname=</b><i>HOSTNAME</i></dt> 
<dd>use <i>HOSTNAME</i> for your irc session</dd> 
<dt><b>-v, --version</b></dt> 
<dd>display the version of Irssi</dd> 
<dt><b>-?, --help</b></dt> 
<dd>show a help message</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>Irssi</b> has a solid amount of documentation available; check /HELP or look online at https://irssi.org</p> <h2>FILES</h2>
<dl> 
<dt><i>~/.irssi/config</i></dt> 
<dd>personal configuration file</dd> 
<dt><i>~/.irssi/config.autosave</i></dt> 
<dd>automatic save of the personal config file when it was changed externally</dd> 
<dt><i>~/.irssi/default.theme</i></dt> 
<dd>default irssi theme</dd> 
<dt><i>~/.irssi/away.log</i></dt> 
<dd>logged messages in away status</dd> 
<dt><i>~/.irssi/scripts/</i></dt> 
<dd>default scripts directory</dd> 
<dt><i>~/.irssi/scripts/autorun/</i></dt> 
<dd>directory containing links to scripts that should be loaded automatically on startup</dd> 
<dt><i>~/.irssi/startup</i></dt> 
<dd>file containing a list of commands to execute on startup</dd>
</dl> <h2>AUTHORS/CREDITS</h2>
<p><b>Irssi</b> was written by Timo Sirainen; this manpage was written by Istvan Sebestyen, Stefan Tomanek, Geert Hauwaerts.</p>
