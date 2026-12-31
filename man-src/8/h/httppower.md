---
title: "httppower(8)"
name: "httppower"
section: "8"
letter: "h"
url: "/docs/linux/man/8-httppower/"
description: "httppower – communicate with HTTP based power distribution units"
---

<p>httppower – communicate with HTTP based power distribution units</p> <h2>SYNOPSIS</h2>
<pre><code>httppower [--url URL] [--header string] [--cookies] [--verbose]</code></pre><h2>DESCRIPTION</h2>
<p><b>httppower</b> is a helper program for <b>powerman</b> which enables it to communicate with HTTP based power distribution units. It is run interactively by the powerman daemon.</p> <h2>OPTIONS</h2>
<dl> 
<dt><i>-u, --url URL</i></dt> 
<dd>Set the base URL.</dd> 
<dt><i>-H, --header string</i></dt> 
<dd>Set extra HEADER to use.</dd> 
<dt><i>-c, --cookies</i></dt> 
<dd>Enable cookies in session.</dd> 
<dt><i>-v, --verbose</i></dt> 
<dd>Increase output verbosity.</dd>
</dl> <h2>INTERACTIVE COMMANDS</h2>
<p>The following commands are accepted at the httppower&gt; prompt:</p>
<dl> 
<dt><i>auth user:pass</i></dt> 
<dd>Authenticate to the base URL with specified user and password, using ``basic'' HTTP authentication which sends the user and password over the network in plain text.</dd> 
<dt><i>seturl URL</i></dt> 
<dd>Set the base URL. Overrides the command line option.</dd> 
<dt><i>setheader [string data]</i></dt> 
<dd>Set extra HEADER to use. Do not specify data to clear. Overrides the command line option.</dd> 
<dt><i>cookies &lt;enable|disable&gt;</i></dt> 
<dd>Enable or disable use of cookies. Overrides the command line option.</dd> 
<dt><i>get [URL-suffix]</i></dt> 
<dd>Send an HTTP GET to the base URL with the optional URL-suffix appended.</dd> 
<dt><i>post [URL-suffix] &lt;string data&gt;</i></dt> 
<dd>Send an HTTP POST to the base URL with the optional URL-suffix appended, and string data as argument. Typically, the data is key=value pairs (multiple of which can be concatenated with the &amp;-symbol), but there can be exceptions.</dd> 
<dt><i>put [URL-suffix] &lt;string data&gt;</i></dt> 
<dd>Send an HTTP PUT to the base URL with the optional URL-suffix appended, and string data as argument.  </dd>
</dl> <h2>FILES</h2>
<p>/usr/sbin/httppower <br/> /etc/powerman/powerman.conf</p>
 <h2>ORIGIN</h2>
<p>PowerMan was originally developed by Andrew Uselton on LLNL's Linux clusters. This software is open source and distributed under the terms of the GNU GPL.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-powerman/">powerman</a></b>(1), <b><a href="/docs/linux/man/8-powermand/">powermand</a></b>(8), <b><a href="/docs/linux/man/8-httppower/">httppower</a></b>(8), <b><a href="/docs/linux/man/8-plmpower/">plmpower</a></b>(8), <b><a href="/docs/linux/man/8-vpcd/">vpcd</a></b>(8), <b><a href="/docs/linux/man/5-powerman-conf/">powerman.conf</a></b>(5), <b><a href="/docs/linux/man/5-powerman-dev/">powerman.dev</a></b>(5).</p>
<p><b>http://github.com/chaos/powerman</b></p>
