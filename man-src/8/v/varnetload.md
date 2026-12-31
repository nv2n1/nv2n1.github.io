---
title: "varnetload(8)"
name: "varnetload"
section: "8"
letter: "v"
url: "/docs/linux/man/8-varnetload/"
description: "varnetload – tool to create reproducible network traffic"
---

<p>varnetload – tool to create reproducible network traffic</p> <h2>SYNOPSIS</h2>
<pre><code>varnetload [-d delay] [-t time to run] [-u url]</code></pre><h2>DESCRIPTION</h2>
<p><b>varnetload</b> is a simple python script to create reproducible sustained network traffic.</p>
<p>In order to use it effectively, you need to have an HTTP server present in your local LAN where you can put files. Upload a large HTML (or any other kind of file) to the HTTP server. Use the -u option of the script to point to that URL. Play with the delay option to vary the load put on your network.</p>

<dl> 
<dt>delay</dt> 
<dd>Sets delay between individual downloads in milliseconds. Default value is 1000. But you my find values range from 0 to 500 more useful.</dd> 
<dt>time to run</dt> 
<dd>Sets total run time in seconds. Default value is 60.</dd> 
<dt>url</dt> 
<dd>Sets downloaded resource. Default is http://myhost.mydomain/index.html.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-tuned/">tuned</a>(8) <a href="/docs/linux/man/8-diskdevstat/">diskdevstat</a>(8) <a href="/docs/linux/man/8-netdevstat/">netdevstat</a>(8) <a href="/docs/linux/man/8-scomes/">scomes</a>(8)</p> <h2>AUTHOR</h2>
<p>Written by Phil Knirsch &lt;pknirsch@redhat.com&gt;.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to https://bugzilla.redhat.com/.</p>
