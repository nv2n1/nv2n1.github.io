---

title: "hman(1)"
name: "hman"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hman/"
description: "hman – browse the on-line manual pages"
---

<p>hman – browse the on-line manual pages</p> <h2>SYNOPSIS</h2>
<pre><code>hman [ -P browser ] [ -H host ] [ section ] name
hman [ -P browser ] [ -H host ] [ section ] [ index ]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>hman</b> script is an interface to <a href="/docs/linux/man/1-man2html/">man2html</a>(1) that allows you to enter man page requests at the command line and view the output in your favourite browser. The behaviour reminds of that of <b><a href="/docs/linux/man/1-man/">man</a></b>(1) so that many people will be able to alias <b>hman</b> to <b>man</b>. If the browser used is netscape, and an incarnation of netscape is running already, <b>hman</b> will pass the request to the existing browser.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-P browser</b></dt> 
<dd>Specify which browser (like lynx, xmosaic, arena, chimera, netscape, amaya, ...) to use. This option overrides the <b>MANHTMLPAGER</b> environment variable. The default is <b>sensible-browser</b>. <br/> A special value <i>lynxcgi</i> can be used for the non-httpd version of <b>lynx</b>, but this requires the <b><a href="/docs/linux/man/1-lynx/">lynx</a></b>(1) command to be installed and approprietly configured.</dd> 
<dt><b>-H host</b></dt> 
<dd>Specify from what host to get the man pages. This option overrides the <b>MANHTMLHOST</b> environment variable. The default is <b>localhost</b>.  </dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt>MANHTMLPAGER</dt> 
<dd>The default browser to use is selected using this environment variable.</dd> 
<dt>MANHTMLHOST</dt> 
<dd>The default host to use is selected using this environment variable.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-man/">man</a></b>(1), <b><a href="/docs/linux/man/1-man2html/">man2html</a></b>(1), <b>arena</b>(1), <b><a href="/docs/linux/man/1-lynx/">lynx</a></b>(1), <b><a href="/docs/linux/man/1-sensible-browser/">sensible-browser</a></b>(1), <b>netscape</b>(1), <b>xmosaic</b>(1), <b>glimpse</b>(1)</p>
<p>http://www.mcom.com/newsref/std/x-remote.html</p>
