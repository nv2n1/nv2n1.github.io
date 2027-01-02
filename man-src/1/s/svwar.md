---
title: "svwar(1)"
name: "svwar"
section: "1"
letter: "s"
url: "/docs/linux/man/1-svwar/"
description: "svwar.py – extension line scanner"
---

<p>svwar.py – extension line scanner</p> <h2>SYNOPSIS</h2>
<pre><code>svwar.py [options] target</code></pre><h2>DESCRIPTION</h2>
<p>examples: svwar.py <b>-e100-999</b> udp://10.0.0.1:5080 svwar.py <b>-d</b> dictionary.txt 10.0.0.2</p> <h2>OPTIONS</h2>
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
<dt><b>-d</b> DICTIONARY, <b>--dictionary</b>=<i>DICTIONARY</i></dt> 
<dd>specify a dictionary file with possible extension names or - for stdin</dd> 
<dt><b>-m</b> OPTIONS, <b>--method</b>=<i>OPTIONS</i></dt> 
<dd>specify a request method. The default is REGISTER. Other possible methods are OPTIONS and INVITE</dd> 
<dt><b>-e</b> RANGE, <b>--extensions</b>=<i>RANGE</i></dt> 
<dd>specify an extension or extension range example: <b>-e</b> 100-999,1000-1500,9999</dd> 
<dt><b>-z</b> PADDING, <b>--zeropadding</b>=<i>PADDING</i></dt> 
<dd>the number of zeros used to padd the username. the options &quot;-e 1-9999 <b>-z</b> 4&quot; would give 0001 0002 0003 ... 9999</dd> 
<dt><b>--force</b></dt> 
<dd>Force scan, ignoring initial sanity checks.</dd> 
<dt><b>-T</b> TEMPLATE, <b>--template</b>=<i>TEMPLATE</i></dt> 
<dd>A format string which allows us to specify a template for the extensions example svwar.py <b>-e</b> 1-999 <b>--template=</b>&quot;123%#04i999&quot; would scan between 1230001999 to 1230999999&quot;</dd> 
<dt><b>-D</b>, <b>--enabledefaults</b></dt> 
<dd>Scan for default / typical extensions such as 1000,2000,3000 ... 1100, etc. This option is off by default. Use <b>--enabledefaults</b> to enable this functionality</dd> 
<dt><b>--maximumtime</b>=<i>MAXIMUMTIME</i></dt> 
<dd>Maximum time in seconds to keep sending requests without receiving a response back</dd> 
<dt><b>--domain</b>=<i>DOMAIN</i></dt> 
<dd>force a specific domain name for the SIP message, eg. <b>-d</b> example.org</dd> 
<dt><b>--debug</b></dt> 
<dd>Print SIP messages received</dd> 
<dt><b>-6</b></dt> 
<dd>Scan an IPv6 address</dd>
<dd>Sipvicious extension line scanner scans SIP PaBXs for valid extension lines. <p>Copyright (C) 2021 Sandro Gauci &lt;sandro@enablesecurity.com&gt;</p> </dd> 
 
<dd>This program is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</dd> 
 
<dd>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</dd> 
 
<dd>You should have received a copy of the GNU General Public License along with this program. If not, see &lt;http://www.gnu.org/licenses/&gt;.</dd></dl> <h2>SEE ALSO</h2>
<p>The full documentation for <b>svwar.py</b> can be found on GitHub at &lt;https://github.com/enablesecurity/sipvicious/wiki&gt;.</p>
