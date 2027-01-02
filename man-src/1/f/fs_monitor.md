---
title: "fs_monitor(1)"
name: "fs_monitor"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fs_monitor/"
description: "fs_monitor – Enable client logging to a remote monitoring station"
---

<p>fs_monitor – Enable client logging to a remote monitoring station</p> <h2>SYNOPSIS</h2>
<p>fs monitor [-server &lt;hostname/IP address or 'off'&gt;] [-help]</p><p>fs mariner [-server &lt;hostname/IP address or 'off'&gt;] [-help]</p><h2>DESCRIPTION</h2>
<p>The <b>fs monitor</b> command (aka <b>mariner</b>) sets the cache monitor host address (or turns it off).</p> <h2>CAUTIONS</h2>
<p>This command is hidden since the necessary remote monitoring component, <b>venusmon</b>, is not part of OpenAFS. This system is not currently distributed or supported.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-server</b> &lt;<i>hostname/IP address or 'off'</i>&gt;</dt> 
<dd>Name (or address) of the <b>venusmon</b> host that monitoring information should be sent to. Setting the server to <i>off</i> turns off monitoring.</dd> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must be super-user on the local machine.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2009 Steven Jenkins &lt;steven@endpoint.com&gt;</p>
<p>This documentation is covered by the BSD License as written in the doc/LICENSE file. This man page was written by Steven Jenkins for OpenAFS.</p>
