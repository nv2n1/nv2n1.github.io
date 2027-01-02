---
title: "svmap(1)"
name: "svmap"
section: "1"
letter: "s"
url: "/docs/linux/man/1-svmap/"
description: "svmap.py – scanner that searches for SIP devices on a given network"
---

<p>svmap.py – scanner that searches for SIP devices on a given network</p> <h2>SYNOPSIS</h2>
<pre><code>svmap.py [options] host1 host2 hostrange</code></pre><h2>DESCRIPTION</h2>
<p>Scans for SIP devices on a given network</p>
<p>examples:</p>
<p>svmap.py 10.0.0.1-10.0.0.255 172.16.131.1 sipvicious.org/22 10.0.1.1/241.1.1.1-20 1.1.2-20.* 4.1.*.*</p>
<p>svmap.py <b>-s</b> session1 <b>--randomize</b> 10.0.0.1/8</p>
<p>svmap.py <b>--resume</b> session1 <b>-v</b></p>
<p>svmap.py <b>-p5060-5062</b> 10.0.0.3-20 <b>-m</b> INVITE</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--version</b></dt> 
<dd>show program's version number and exit</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Increase verbosity</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Quiet mode</dd> 
<dt><b>-p</b> PORT, <b>--port</b>=<i>PORT</i></dt> 
<dd>Destination port or port ranges of the SIP device - eg <b>-p5060</b>,5061,8000-8100</dd> 
<dt><b>-P</b> PORT, <b>--localport</b>=<i>PORT</i></dt> 
<dd>Source port for our packets</dd> 
<dt><b>-x</b> IP, <b>--externalip</b>=<i>IP</i></dt> 
<dd>IP Address to use as the external ip. Specify this if you have multiple interfaces or if you are behind NAT</dd> 
<dt><b>-b</b> BINDINGIP, <b>--bindingip</b>=<i>BINDINGIP</i></dt> 
<dd>By default we bind to all interfaces. This option overrides that and binds to the specified ip address</dd> 
<dt><b>-t</b> SELECTTIME, <b>--timeout</b>=<i>SELECTTIME</i></dt> 
<dd>This option allows you to trottle the speed at which packets are sent. Change this if you're losing packets. For example try 0.5.</dd> 
<dt><b>-R</b>, <b>--reportback</b></dt> 
<dd>Send the author an exception traceback. Currently sends the command line parameters and the traceback</dd> 
<dt><b>-A</b>, <b>--autogetip</b></dt> 
<dd>Automatically get the current IP address. This is useful when you are not getting any responses back due to SIPVicious not resolving your local IP.</dd> 
<dt><b>-s</b> NAME, <b>--save</b>=<i>NAME</i></dt> 
<dd>save the session. Has the benefit of allowing you to resume a previous scan and allows you to export scans</dd> 
<dt><b>--resume</b>=<i>NAME</i></dt> 
<dd>resume a previous scan</dd> 
<dt><b>-c</b>, <b>--enablecompact</b></dt> 
<dd>enable compact mode. Makes packets smaller but possibly less compatible</dd> 
<dt><b>--randomscan</b></dt> 
<dd>Scan random IP addresses</dd> 
<dt><b>-i</b> scan1, <b>--input</b>=<i>scan1</i></dt> 
<dd>Scan IPs which were found in a previous scan. Pass the session name as the argument</dd> 
<dt><b>-I</b> scan1, <b>--inputtext</b>=<i>scan1</i></dt> 
<dd>Scan IPs from a text file - use the same syntax as command line but with new lines instead of commas. Pass the file name as the argument</dd> 
<dt><b>-m</b> METHOD, <b>--method</b>=<i>METHOD</i></dt> 
<dd>Specify the request method - by default this is OPTIONS.</dd> 
<dt><b>-d</b>, <b>--debug</b></dt> 
<dd>Print SIP messages received</dd> 
<dt><b>--first</b>=<i>FIRST</i></dt> 
<dd>Only send the first given number of messages (i.e. usually used to scan only X IPs)</dd> 
<dt><b>-e</b> EXTENSION, <b>--extension</b>=<i>EXTENSION</i></dt> 
<dd>Specify an extension - by default this is not set</dd> 
<dt><b>--randomize</b></dt> 
<dd>Randomize scanning instead of scanning consecutive ip addresses</dd> 
<dt><b>--srv</b></dt> 
<dd>Scan the SRV records for SIP on the destination domain name.The targets have to be domain names - example.org domain1.com</dd> 
<dt><b>--fromname</b>=<i>FROMNAME</i></dt> 
<dd>Specify a name for the from header in requests</dd> 
<dt><b>-6</b>, <b>--ipv6</b></dt> 
<dd>Scan an IPv6 address</dd>
<dd>SIPvicious SIP scanner searches for SIP devices on a given network. <p>Copyright (C) 2021 Sandro Gauci &lt;sandro@enablesecurity.com&gt;</p> </dd> 
 
<dd>This program is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</dd> 
 
<dd>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</dd> 
 
<dd>You should have received a copy of the GNU General Public License along with this program. If not, see &lt;http://www.gnu.org/licenses/&gt;.</dd></dl> <h2>SEE ALSO</h2>
<p>The full documentation for <b>svmap.py</b> can be found on GitHub at &lt;https://github.com/enablesecurity/sipvicious/wiki&gt;.</p>
