---
title: "tkdict(1)"
name: "tkdict"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tkdict/"
description: "tkdict – a perl client for accessing network dictionary servers"
---

<p>tkdict – a perl client for accessing network dictionary servers</p> <h2>SYNOPSIS</h2>
<pre><code>tkdict [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p><b>tkdict</b> is a Perl/Tk client for the Dictionary server protocol (DICT), which is used to query natural dictionaries hosted on a remote machine.</p>
<p>At the moment it's not very user oriented, since I've just been creating an interface to the protocol.</p>
<p>There is more information available in the <b>Help</b> menu when running <b>tkdict</b>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b> <i>server</i> or <b>-host</b> <i>server</i></dt> 
<dd>The hostname for the DICT server.</dd> 
<dt><b>-p</b> <i>port</i> or <b>-port</b> <i>port</i></dt> 
<dd>Specify the port for connections (default is 2628, from RFC 2229).</dd> 
<dt><b>-c</b> <i>string</i> or <b>-client</b> <i>string</i></dt> 
<dd>Specify the CLIENT identification string sent to the DICT server.</dd> 
<dt><b>-help</b></dt> 
<dd>Display a short help message including command-line options.</dd> 
<dt><b>-doc</b></dt> 
<dd>Display the full documentation for <b>tkdict</b>.</dd> 
<dt><b>-version</b></dt> 
<dd>Display the version of <b>tkdict</b></dd> 
<dt><b>-verbose</b></dt> 
<dd>Display verbose information as <b>tkdict</b> runs.</dd> 
<dt><b>-debug</b></dt> 
<dd>Display debugging information as <b>tkdict</b> runs. Useful mainly for developers.</dd>
</dl> <h2>KNOWN BUGS AND LIMITATIONS</h2>
<ul> <li><b>tkdict</b> doesn't know how to handle firewalls.</li> <li>The authentication aspects of RFC 2229 aren't currently supported.</li> <li>See the <b>ToDo</b> page under the <b>Help</b> menu.</li>
</ul> <h2>SEE ALSO</h2>
<dl> 
<dt>www.dict.org</dt> 
<dd>The DICT home page, with all sorts of useful information. There are a number of other DICT clients available.</dd> 
<dt>dict</dt> 
<dd>The C dict client written by Rik Faith; the options are pretty much lifted from Rik's client.</dd> 
<dt>RFC 2229</dt> 
<dd>The document which defines the DICT network protocol. <p>http://www.cis.ohio-state.edu/htbin/rfc/rfc2229.html</p> </dd> 
<dt>Net::Dict</dt> 
<dd>The perl module which implements the client API for RFC 2229. It includes a command-line perl client, <b>dict</b>, as well as <b>tkdict</b>.</dd>
</dl> <h2>VERSION</h2>
<p>$Revision: 1.1.1.1 $</p> <h2>AUTHOR</h2>
<p>Neil Bowers &lt;neil@bowers.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001-2002 Neil Bowers. All rights reserved.</p>
<p>This script is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
