---
title: "thumbor(1)"
name: "thumbor"
section: "1"
letter: "t"
url: "/docs/linux/man/1-thumbor/"
description: "thumbor – Thumbnailing service"
---

<p>thumbor – Thumbnailing service</p> <h2>DESCRIPTION</h2>
<p>usage: thumbor [-h] [--version] [-p PORT] [-i IP] [-f FD] [-c CONF]</p>
<dl> 
 
<dd>[-k KEYFILE] [-l LOG_LEVEL] [-a APP]</dd>
</dl>
<p>thumbor server</p> <h3>optional arguments:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>--version</b></dt> 
<dd>show program's version number and exit</dd> 
<dt><b>-p</b> PORT, <b>--port</b> PORT</dt> 
<dd>The port to run this thumbor instance at [default: 8888].</dd> 
<dt><b>-i</b> IP, <b>--ip</b> IP</dt> 
<dd>The host address to run this thumbor instance at [default: 0.0.0.0].</dd> 
<dt><b>-f</b> FD, <b>--fd</b> FD</dt> 
<dd>The file descriptor number or path to listen for connections on (<b>--port</b> and <b>--ip</b> will be ignored if this is set)[default: None].</dd> 
<dt><b>-c</b> CONF, <b>--conf</b> CONF</dt> 
<dd>The path of the configuration file to use for this thumbor instance [default: None].</dd> 
<dt><b>-k</b> KEYFILE, <b>--keyfile</b> KEYFILE</dt> 
<dd>The path of the configuration file to use for this thumbor instance [default: None].</dd> 
<dt><b>-l</b> LOG_LEVEL, <b>--log-level</b> LOG_LEVEL</dt> 
<dd>The log level to be used. Possible values are: debug, info, warning, error, critical or notset. [default: warning].</dd> 
<dt><b>-a</b> APP, <b>--app</b> APP</dt> 
<dd>A custom app to use for this thumbor server in case you subclassed ThumborServiceApp [default: thumbor.app.ThumborServiceApp].</dd>
</dl> <h2>SEE ALSO</h2>
<p>The full documentation for <b>thumbor</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>thumbor</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info thumbor</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
