---
title: "svcrash(1)"
name: "svcrash"
section: "1"
letter: "s"
url: "/docs/linux/man/1-svcrash/"
description: "svcrash.py – stop unauthorized scans from svcrack/svwar tool"
---

<p>svcrash.py – stop unauthorized scans from svcrack/svwar tool</p> <h2>SYNOPSIS</h2>
<pre><code>svcrash.py [options]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>--version</b></dt> 
<dd>show program's version number and exit</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>--auto</b></dt> 
<dd>Automatically send responses to attacks</dd> 
<dt><b>--astlog</b>=<i>ASTLOG</i></dt> 
<dd>Path for the asterisk full logfile</dd> 
<dt><b>-d</b> IPADDR</dt> 
<dd>specify attacker's ip address</dd> 
<dt><b>-p</b> PORT</dt> 
<dd>specify attacker's port</dd> 
<dt><b>-b</b></dt> 
<dd>bruteforce the attacker's port</dd>
<dd>Sipvicious crash exploits a bug in svwar/svcrack.py to stop unauthorized scans from flooding the network. <p>Copyright (C) 2021 Sandro Gauci &lt;sandro@enablesecurity.com&gt;</p> </dd> 
 
<dd>This program is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</dd> 
 
<dd>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</dd> 
 
<dd>You should have received a copy of the GNU General Public License along with this program. If not, see &lt;http://www.gnu.org/licenses/&gt;.</dd></dl> <h2>SEE ALSO</h2>
<p>The full documentation for <b>svcrash.py</b> can be found on GitHub at &lt;https://github.com/enablesecurity/sipvicious/wiki&gt;.</p>
