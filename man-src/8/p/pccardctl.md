---
title: "pccardctl(8)"
name: "pccardctl"
section: "8"
letter: "p"
url: "/docs/linux/man/8-pccardctl/"
description: "pccardctl – PCMCIA card control utility lspcmcia - display extended PCMCIA debugging information"
---

<p>pccardctl – PCMCIA card control utility <br/> lspcmcia - display extended PCMCIA debugging information</p>
 <h2>SYNOPSIS</h2>
<pre><code>pccardctl [-V] [-v ...] command [socket]
lspcmcia [-V] [-v ...] [socket]</code></pre><h2>DESCRIPTION</h2>
<p><b>pccardctl</b> is used to monitor and control the state of PCMCIA sockets. If a socket number is specified, the command will be applied to just one socket; otherwise, all sockets will be affected.</p>
<p>If <b>pccardctl</b> is executed by root, all commands are available. If it is executed by an unpriviledged user, only the informational commands are accessible.</p>
<p><b>lspcmcia</b> is an alias for <b>pccardctl ls</b>, provided for convenience.</p> <h2>COMMANDS</h2>
<dl> 
<dt><b>status</b></dt> 
<dd>Display the current socket status flags.</dd> 
<dt><b>config</b></dt> 
<dd>Display the socket configuration, including power settings, interrupt and I/O window settings, and configuration registers. --not yet implemented</dd> 
<dt><b>ident</b></dt> 
<dd>Display card identification information, including product identification strings, manufacturer ID codes, and function ID codes. Not yet implemented for cardbus cards. Use lspci instead.</dd> 
<dt><b>info</b></dt> 
<dd>Much like the <b>ident</b> command, but its output is formatted as a series of Bourne-stype shell variable definitions for use in scripts. Not yet implemented for cardbus cards.</dd> 
<dt><b>ls</b></dt> 
<dd>Display extended debugging information about the PCMCIA sockets and devices present in the system.</dd> 
<dt><b>suspend</b></dt> 
<dd>Shut down and then disable power for a socket.</dd> 
<dt><b>resume</b></dt> 
<dd>Restore power to a socket, and re-configure for use.</dd> 
<dt><b>eject</b></dt> 
<dd>Notify all client drivers that this card will be ejected, then cut power to the socket.</dd> 
<dt><b>insert</b></dt> 
<dd>Notify all client drivers that this card has just been inserted.  </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-V</b></dt> 
<dd>Show version information and exit.</dd> 
<dt><b>-v</b></dt> 
<dd>Increase the verbosity of the <b>ls</b> command. Giving this option twice increases verbosity further.  </dd>
</dl> <h2>AUTHOR</h2>
<p>Daniel Ritz - daniel.ritz@gmx.ch <br/> based upon the original cardctl man page by <br/> David Hinds - dahinds@users.sourceforge.net</p>
