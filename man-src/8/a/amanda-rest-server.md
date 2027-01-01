---
title: "amanda-rest-server(8)"
name: "amanda-rest-server"
section: "8"
letter: "a"
url: "/docs/linux/man/8-amanda-rest-server/"
description: "amanda-rest-server – Start or stop the Amanda Rest Server"
---

<p>amanda-rest-server – Start or stop the Amanda Rest Server</p> <h2>SYNOPSIS</h2>
<pre><code>amanda-rest-server [--help] [--version] [--development] [start | stop]</code></pre><h2>DESCRIPTION</h2>
<p><b>amanda-rest-server</b> start the Amanda Rest Server.</p> <h2>OPTIONS</h2>
<p>--development</p>
<p>Help debugging server error.</p>
<p>start</p>
<p>Start the Amanda Rest Server.</p>
<p>stop</p>
<p>Stop the Amanda Rest Server.</p> <h2>CONFIGURATIONS</h2>
<p>The configurationmust be in the <b>/etc/amanda/amanda.conf</b> file.</p>
<p><b>rest-api-port</b> <i>port</i></p>
<p>The port the rest server is listening.</p>
<p><b>rest-ssl-cert</b> <i>string</i></p>
<p>The path to the certicate file for ssl connection.</p>
<p><b>rest-ssl-key</b> <i>string</i></p>
<p>The path to the key file for ssl connection.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-amanda/">amanda</a></b>(8), <b><a href="/docs/linux/man/8-amanda/">amanda</a></b>(8)</p>
<p>The Amanda Wiki: : http://wiki.zmanda.com/</p> <h2>AUTHOR</h2>
<p><b>Jean-Louis Martineau</b> &lt;martineau@zmanda.com&gt;</p>
<p>Zmanda, Inc. (http://www.zmanda.com)</p>
