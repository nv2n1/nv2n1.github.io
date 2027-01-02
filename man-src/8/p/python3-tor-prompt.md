---
title: "python3-tor-prompt(8)"
name: "python3-tor-prompt"
section: "8"
letter: "p"
url: "/docs/linux/man/8-python3-tor-prompt/"
description: "tor-prompt – a stem direct access implementation to Tor's control interface"
---

<p>tor-prompt – a stem direct access implementation to Tor's control interface</p> <h2>SYNOPSIS</h2>
<pre><code>tor-prompt [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>tor-prompt</b> acts like a standard python interpreter with a Tor connection available via your 'controller' variable</p>

<p>List of available options:</p>
<dl> 
<dt><b>/help</b></dt> 
<dd>provides information for interpreter and tor commands</dd> 
<dt><b>/events</b></dt> 
<dd>prints events that we've received</dd> 
<dt><b>/info</b></dt> 
<dd>general information for a relay</dd> 
<dt><b>/python</b></dt> 
<dd>enable or disable support for running python commands</dd> 
<dt><b>/quit</b></dt> 
<dd>shuts down the interpreter</dd> 
<dt>For more information use</dt> 
<dd><b>'/help [OPTION]'</b></dd>
</dl> <h2>AUTHOR</h2>
<p>This manual page was initially written by Ulises Vitulli &lt;<i>dererk@debian.org</i>&gt;, for the Debian project.</p> <h2>COPYRIGHT</h2>
<p>2011-2016 Damian Johnson</p>
