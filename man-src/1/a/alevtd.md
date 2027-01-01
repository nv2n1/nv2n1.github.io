---

title: "alevtd(1)"
name: "alevtd"
section: "1"
letter: "a"
url: "/docs/linux/man/1-alevtd/"
description: "alevtd – webserver for videotext pages"
---

<p>alevtd – webserver for videotext pages</p> <h2>SYNOPSIS</h2>
<pre><code>alevtd [ options ]</code></pre><h2>DESCRIPTION</h2>
<p><b>alevtd</b> is http daemon which serves videotext pages as HTML. Tune in some station with a utility like v4lctl or some TV application. Then start it and point your browser to http://localhost:5654/</p>
<p>Pages may be requested either in HTML format (http://localhost:5654/&lt;page&gt;/ or http://localhost:5654/&lt;page&gt;/&lt;subpage&gt;.html) or in ASCII text format (http://localhost:5654/&lt;page&gt;/&lt;subpage&gt;.txt). Subpage &quot;00&quot; can be used for pages without subpages.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>print a short <b>h</b>elp text and the default values for all options.</dd> 
<dt><b>-v dev</b></dt> 
<dd>set <b>v</b>bi device (default: /dev/vbi0).</dd> 
<dt><b>-d</b></dt> 
<dd>enable <b>d</b>ebug output.</dd> 
<dt><b>-s</b></dt> 
<dd>Write a start/stop notice and serious errors to the <b>s</b>yslog. Specify this option twice to get a verbose log (additional log events like dropped connections).</dd> 
<dt><b>-t sec</b></dt> 
<dd>set network <b>t</b>imeout to &gt;sec&lt; seconds.</dd> 
<dt><b>-c n</b></dt> 
<dd>set the number of allowed parallel <b>c</b>onnections to &gt;n&lt;. This is a per-thread limit.</dd> 
<dt><b>-p port</b></dt> 
<dd>listen on <b>p</b>ort &gt;port&lt; for incoming connections. Default 5654.</dd> 
<dt><b>-n hostname</b></dt> 
<dd>set the host<b>n</b>ame which the server should use (required for redirects).</dd> 
<dt><b>-i ip</b></dt> 
<dd>bind to <b>I</b>P-address &gt;ip&lt;.</dd> 
<dt><b>-l log</b></dt> 
<dd><b>l</b>og all requests to the logfile &gt;log&lt; (common log format). Using &quot;-&quot; as filename makes alevtd print the access log to stdout, which is only useful together with the -F switch (see below).</dd> 
<dt><b>-L log</b></dt> 
<dd>same as above, but additional flush every line. Useful if you want monitor the logfile with tail -f.</dd> 
<dt><b>-u user</b></dt> 
<dd>set <b>u</b>id to &gt;user&lt; (after binding to the tcp port). This option is allowed for root only.</dd> 
<dt><b>-g group</b></dt> 
<dd>set <b>g</b>id to &gt;group&lt; (after binding to the tcp port). This option is allowed for root only.</dd> 
<dt><b>-F</b></dt> 
<dd>don't run as daemon. alevtd will not fork into background, not detach from terminal and report errors to stderr.</dd> 
<dt><b>-r</b></dt> 
<dd>poll tv frequency, clear vtx page cache if a frequency change was detected.</dd>
</dl> <h2>SEE ALSO</h2>
<p>alevt(1), <a href="/docs/linux/man/1-xawtv/">xawtv</a>(1), <a href="/docs/linux/man/1-v4lctl/">v4lctl</a>(1)</p> <h2>AUTHOR</h2>
<p>Gerd Knorr &lt;kraxel@goldbach.in-berlin.de&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2000 Gerd Knorr &lt;kraxel@goldbach.in-berlin.de&gt;</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 675 Mass Ave, Cambridge, MA 02139, USA.</p>
