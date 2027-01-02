---
title: "rconclt(1)"
name: "rconclt"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rconclt/"
description: "rconclt – Client implementation for RCON protocol"
---

<p>rconclt – Client implementation for RCON protocol</p> <h2>DESCRIPTION</h2>
<p>usage: rconclt [-h] [-B] [-c file] [-d] [-t seconds]</p>
<dl> 
 
<dd>server command [argument ...]</dd>
</dl>
<p>A Minecraft RCON client.</p> <h3>positional arguments:</h3>
<dl> 
<dt>server</dt> 
<dd>the server to connect to</dd> 
<dt>command</dt> 
<dd>command to execute on the server</dd> 
<dt>argument</dt> 
<dd>arguments for the command</dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-B</b>, <b>--battleye</b></dt> 
<dd>use BattlEye RCon instead of Source RCON</dd> 
<dt><b>-c</b>, <b>--config</b> file</dt> 
<dd>the configuration file</dd> 
<dt><b>-d</b>, <b>--debug</b></dt> 
<dd>print additional debug information</dd> 
<dt><b>-t</b>, <b>--timeout</b> seconds</dt> 
<dd>connection timeout in seconds</dd>
</dl> <h2>SEE ALSO</h2>
<p>The full documentation for <b>rconclt</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>rconclt</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info rconclt</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
