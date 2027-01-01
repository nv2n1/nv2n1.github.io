---

title: "webhttrack(1)"
name: "webhttrack"
section: "1"
letter: "w"
url: "/docs/linux/man/1-webhttrack/"
description: "webhttrack – offline browser : copy websites to a local directory"
---

<p>webhttrack – offline browser : copy websites to a local directory</p> <h2>SYNOPSIS</h2>
<pre><code>webhttrack [ keyword value [ keyword value .. ] ]</code></pre><h2>DESCRIPTION</h2>
<p><b>webhttrack</b> this program is a script frontend to <b><a href="/docs/linux/man/1-httrack/">httrack</a></b>(1) and <b><a href="/docs/linux/man/1-htsserver/">htsserver</a></b>(1) , a website copier.</p> <h2>EXAMPLES</h2>
<dl> 
<dt><b>webhttrack lang 1</b></dt> 
<dd>will launch the webhttrack server frontend, and the default system browser, with &quot;lang&quot; set to &quot;english&quot; (language #1)</dd>
</dl> <h2>FILES</h2>
<p><i>/etc/httrack.conf</i></p>
<p>The system wide configuration file.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt>HOME</dt> 
<dd>Is being used if you defined in /etc/httrack.conf the line <i>path ~/websites/#</i></dd>
</dl> <h2>DIAGNOSTICS</h2>
<p>Errors/Warnings are reported to <i>hts-log.txt</i> located in the destination directory.</p>
 <h2>BUGS</h2>
<p>Please reports bugs to <b>&lt;bugs@httrack.com&gt;.</b> Include a complete, self-contained example that will allow the bug to be reproduced, and say which version of (web)httrack you are using. Do not forget to detail options used, OS version, and any other information you deem necessary.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 1998-2026 Xavier Roche and other contributors</p>
<p>This program is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p> <h2>AVAILABILITY</h2>
<p>The most recent released version of (web)httrack can be found at: <b>https://www.httrack.com</b></p> <h2>AUTHOR</h2>
<p>Xavier Roche &lt;roche@httrack.com&gt;</p> <h2>SEE ALSO</h2>
<p>The <b>HTML</b> documentation (available online at <b>https://www.httrack.com/html/</b> ) contains more detailed information. Please also refer to the <b>httrack FAQ</b> (available online at <b>https://www.httrack.com/html/faq.html</b> )</p>
