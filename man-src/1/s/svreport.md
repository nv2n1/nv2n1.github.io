---
title: "svreport(1)"
name: "svreport"
section: "1"
letter: "s"
url: "/docs/linux/man/1-svreport/"
description: "svreport.py – report engine manage sessions from previous scans with SIPVicious"
---

<p>svreport.py – report engine manage sessions from previous scans with SIPVicious</p> <h2>SYNOPSIS</h2>
<pre><code>svreport.py [command] [options]</code></pre><h2>DESCRIPTION</h2>
<p>Supported commands:</p>
<dl> 
 
<dd>- list: lists all scans</dd>
</dl>
<dl> 
<dt>- export:</dt> 
<dd>exports the given scan to a given format</dd> 
<dt>- delete:</dt> 
<dd>deletes the scan</dd> 
<dt>- stats:</dt> 
<dd>print out some statistics of interest</dd> 
<dt>- search:</dt> 
<dd>search for a specific string in the user agent (svmap)</dd>
</dl>
<p>examples:</p>
<dl> 
 
<dd>svreport.py list</dd> 
 
<dd>svreport.py export <b>-f</b> pdf <b>-o</b> scan1.pdf <b>-s</b> scan1</dd> 
 
<dd>svreport.py delete <b>-s</b> scan1</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>--version</b></dt> 
<dd>show program's version number and exit</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Increase verbosity</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Quiet mode</dd> 
<dt><b>-t</b> SESSIONTYPE, <b>--type</b>=<i>SESSIONTYPE</i></dt> 
<dd>Type of session. This is usually either svmap, svwar or svcrack. If not set I will try to find the best match</dd> 
<dt><b>-s</b> SESSION, <b>--session</b>=<i>SESSION</i></dt> 
<dd>Name of the session</dd> 
<dt><b>-f</b> FORMAT, <b>--format</b>=<i>FORMAT</i></dt> 
<dd>Format type. Can be stdout, pdf, xml, csv or txt</dd> 
<dt><b>-o</b> OUTPUTFILE, <b>--output</b>=<i>OUTPUTFILE</i></dt> 
<dd>Output filename</dd> 
<dt><b>-n</b></dt> 
<dd>Do not resolve the ip address</dd> 
<dt><b>-c</b>, <b>--count</b></dt> 
<dd>Used togather with 'list' command to count the number of entries</dd>
<dd>SIPVicious report engine manages sessions from previous scans with SIPVicious tools and allows you to export these scans. <p>Copyright (C) 2021 Sandro Gauci &lt;sandrogauc@gmail.com&gt;</p> </dd> 
 
<dd>This program is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</dd> 
 
<dd>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</dd> 
 
<dd>You should have received a copy of the GNU General Public License along with this program. If not, see &lt;http://www.gnu.org/licenses/&gt;.</dd></dl> <h2>SEE ALSO</h2>
<p>The full documentation for <b>svreport.py</b> can be found on GitHub at &lt;https://github.com/enablesecurity/sipvicious/wiki&gt;.</p>
