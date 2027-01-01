---
title: "sasl-sample-client(8)"
name: "sasl-sample-client"
section: "8"
letter: "s"
url: "/docs/linux/man/8-sasl-sample-client/"
description: "sasl-sample-client – Sample client program for demonstrating and testing SASL authentication."
---

<p>sasl-sample-client – Sample client program for demonstrating and testing SASL authentication.</p> <h2>SYNOPSIS</h2>
<pre><code>sasl-sample-client [-b min=N,max=N] [-e ssf=N,id=ID] [-m MECH] [-f FLAGS] [-i local=IP,remote=IP] [-p PATH] [-s NAME] [-n FQDN] [-u ID] [-a ID]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>sasl-sample-client</b> command.</p>
<p>This manual page was written for the <b>Debian</b> distribution because the original program does not have a manual page.</p>
<p><b>sasl-sample-client</b> is a program to demonstrate and test SASL authentication. It implements the client part, and the server part is available as sasl-sample-server.</p> <h2>OPTIONS</h2>
<p>A summary of options is included below.</p>
<dl> 
<dt><b>-b</b></dt> 
<dd>Number of bits to use for encryption.</dd>
</dl> <dl> 
<dt>min=N</dt> 
<dd>minimum number of bits to use (1 =&gt; integrity)</dd> 
<dt>max=N</dt> 
<dd>maximum number of bits to use</dd>
</dl> <dl> 
<dt><b>-e</b></dt> 
<dd>Assume external encryption.</dd>
</dl> <dl> 
<dt>ssf=N</dt> 
<dd>external mech provides N bits of encryption</dd> 
<dt>id=ID</dt> 
<dd>external mech provides authentication id ID</dd>
</dl> <dl> 
<dt><b>-m</b></dt> 
<dd>Force use of MECH for security.</dd> 
<dt><b>-f</b></dt> 
<dd>Set security flags.</dd>
</dl> <dl> 
<dt>noplain</dt> 
<dd>require security vs. passive attacks</dd> 
<dt>noactive</dt> 
<dd>require security vs. active attacks</dd> 
<dt>nodict</dt> 
<dd>require security vs. passive dictionary attacks</dd> 
<dt>forwardsec</dt> 
<dd>require forward secrecy</dd> 
<dt>maximum</dt> 
<dd>require all security flags</dd> 
<dt>passcred</dt> 
<dd>attempt to pass client credentials</dd>
</dl> <dl> 
<dt><b>-i</b></dt> 
<dd>Set IP addresses (required by some mechs).</dd>
</dl> <dl> 
<dt>local=IP;PORT</dt> 
<dd>set local address to IP, port PORT</dd> 
<dt>remote=IP;PORT</dt> 
<dd>set remote address to IP, port PORT</dd>
</dl> <dl> 
<dt><b>-p</b></dt> 
<dd>Colon-separated search path for mechanisms.</dd> 
<dt><b>-r</b></dt> 
<dd>Realm to use.</dd> 
<dt><b>-s</b></dt> 
<dd>Service name passed to mechanisms.</dd> 
<dt><b>-n</b></dt> 
<dd>Server fully-qualified domain name.</dd> 
<dt><b>-u</b></dt> 
<dd>User (authorization) id to request.</dd> 
<dt><b>-a</b></dt> 
<dd>Id to authenticate as.</dd> 
<dt><b>-d</b></dt> 
<dd>Disable client-send-first.</dd> 
<dt><b>-l</b></dt> 
<dd>Enable server-send-last.</dd>
</dl> <h2>AUTHOR</h2>
<p>This manual page was written by Fabian Fagerholm fabbe@debian.org for the <b>Debian</b> system (but may be used by others). Permission is granted to redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
